#!/usr/bin/env python3
"""
CAN / OBD-II ISO-TP secret extractor.

  python3 can_solve.py vehicle.dbc vehicle_trace.candump

Steps:
  1. Parse the DBC (messages + signals, Intel & Motorola byte order).
  2. Parse the candump log (supports `(ts) can0 7E8#0102..` and
     `can0  7E8   [8]  01 02 ..` formats).
  3. Find the 0x7DF request 10 03 (Diagnostic Session Control -> Extended).
  4. Decode the first frames AFTER it that carry RPM / coolant / speed
     signals -> key string "RPM:COOLANT_C:SPEED_KMH".
  5. Reassemble ISO-TP multi-frame payload(s) on 0x7E8.
  6. Try many key formats x ciphers x payload offsets, print anything
     containing ctf7{.
No third-party packages required (AES is used if pycryptodome or
cryptography is installed).
"""
import base64
import binascii
import hashlib
import re
import sys
import zlib

FLAG_RE = re.compile(rb"ctf7\{[^}]{0,200}\}")

# --------------------------------------------------------------- DBC parsing
def parse_dbc(path):
    msgs = {}
    cur = None
    bo = re.compile(r"^BO_\s+(\d+)\s+(\w+)\s*:\s*(\d+)")
    sg = re.compile(
        r"^\s*SG_\s+(\w+)\s*(?:\w+\s*)?:\s*(\d+)\|(\d+)@([01])([+-])\s*"
        r"\(\s*([-\d.eE+]+)\s*,\s*([-\d.eE+]+)\s*\)\s*"
        r"\[\s*([-\d.eE+]+)\s*\|\s*([-\d.eE+]+)\s*\]\s*\"([^\"]*)\"")
    for line in open(path, errors="replace"):
        m = bo.match(line)
        if m:
            fid = int(m.group(1)) & 0x1FFFFFFF
            cur = {"name": m.group(2), "dlc": int(m.group(3)), "signals": []}
            msgs[fid] = cur
            continue
        m = sg.match(line)
        if m and cur is not None:
            cur["signals"].append({
                "name": m.group(1), "start": int(m.group(2)),
                "len": int(m.group(3)), "intel": m.group(4) == "1",
                "signed": m.group(5) == "-", "factor": float(m.group(6)),
                "offset": float(m.group(7)), "unit": m.group(10)})
    return msgs


def extract_raw(data, s):
    data = bytes(data) + b"\x00" * (8 - len(data)) if len(data) < 8 else bytes(data)
    n = len(data)
    if s["intel"]:
        v = int.from_bytes(data, "little")
        raw = (v >> s["start"]) & ((1 << s["len"]) - 1)
    else:  # Motorola: start bit is MSB, DBC sawtooth numbering
        raw = 0
        bit = s["start"]
        for _ in range(s["len"]):
            byte, b = divmod(bit, 8)
            raw = (raw << 1) | ((data[byte] >> b) & 1)
            bit = bit - 1 if b != 0 else bit + 15
    if s["signed"] and raw & (1 << (s["len"] - 1)):
        raw -= 1 << s["len"]
    return raw


def decode(msg, data):
    out = {}
    for s in msg["signals"]:
        try:
            raw = extract_raw(data, s)
        except IndexError:
            continue
        out[s["name"]] = raw * s["factor"] + s["offset"]
    return out


# ------------------------------------------------------------ candump parsing
def parse_candump(path):
    frames = []
    a = re.compile(r"\(([\d.]+)\)\s+(\S+)\s+([0-9A-Fa-f]+)#([0-9A-Fa-fR]*)")
    b = re.compile(r"^\s*(?:\(([\d.]+)\)\s+)?(\S+)\s+([0-9A-Fa-f]+)\s+\[(\d+)\]\s+((?:[0-9A-Fa-f]{2}\s*)*)")
    for i, line in enumerate(open(path, errors="replace")):
        m = a.search(line)
        if m:
            d = m.group(4).replace("R", "")
            frames.append((i, int(m.group(3), 16), bytes.fromhex(d)))
            continue
        m = b.match(line)
        if m:
            frames.append((i, int(m.group(3), 16), bytes.fromhex(m.group(5).replace(" ", ""))))
    return frames


# --------------------------------------------------------------------- ISO-TP
def isotp_messages(frames, can_id):
    msgs, buf, need = [], None, 0
    for idx, fid, d in frames:
        if fid != can_id or not d:
            continue
        t = d[0] >> 4
        if t == 0:  # single frame
            ln = d[0] & 0xF
            if ln == 0 and len(d) > 1:  # CAN-FD escape
                ln = d[1]; msgs.append((idx, d[2:2 + ln]))
            else:
                msgs.append((idx, d[1:1 + ln]))
        elif t == 1:  # first frame
            need = ((d[0] & 0xF) << 8) | d[1]
            buf, start = bytearray(d[2:]), idx
            if need == 0:
                need = int.from_bytes(d[2:6], "big"); buf = bytearray(d[6:])
        elif t == 2 and buf is not None:  # consecutive
            buf += d[1:]
            if len(buf) >= need:
                msgs.append((start, bytes(buf[:need]))); buf = None
    if buf is not None:
        print(f"[!] incomplete ISO-TP message on {can_id:#x}: {len(buf)}/{need} bytes")
        msgs.append((start, bytes(buf)))
    return msgs


# -------------------------------------------------------------------- ciphers
def xor(data, key):
    return bytes(c ^ key[i % len(key)] for i, c in enumerate(data))


def rc4(data, key):
    S = list(range(256)); j = 0
    for i in range(256):
        j = (j + S[i] + key[i % len(key)]) & 0xFF; S[i], S[j] = S[j], S[i]
    i = j = 0; out = bytearray()
    for c in data:
        i = (i + 1) & 0xFF; j = (j + S[i]) & 0xFF; S[i], S[j] = S[j], S[i]
        out.append(c ^ S[(S[i] + S[j]) & 0xFF])
    return bytes(out)


def aes_modes(data, key):
    res = []
    if len(key) not in (16, 24, 32):
        return res
    try:
        from Crypto.Cipher import AES
        if len(data) % 16 == 0:
            res.append(("aes-ecb", AES.new(key, AES.MODE_ECB).decrypt(data)))
            if len(data) > 16:
                res.append(("aes-cbc(iv=prefix)", AES.new(key, AES.MODE_CBC, data[:16]).decrypt(data[16:])))
            res.append(("aes-cbc(iv=0)", AES.new(key, AES.MODE_CBC, b"\0" * 16).decrypt(data)))
        res.append(("aes-ctr(nonce=0)", AES.new(key, AES.MODE_CTR, nonce=b"").decrypt(data)))
        if len(data) > 16:
            res.append(("aes-ctr(iv=prefix)", AES.new(key, AES.MODE_CTR, initial_value=data[:16], nonce=b"").decrypt(data[16:])))
            res.append(("aes-gcm(nonce12)", AES.new(key, AES.MODE_GCM, nonce=data[:12]).decrypt(data[12:-16])))
    except ImportError:
        try:
            from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
            def run(mode, d):
                try:
                    dec = Cipher(algorithms.AES(key), mode).decryptor()
                    return dec.update(d) + dec.finalize()
                except Exception:
                    return b""
            if len(data) % 16 == 0:
                res.append(("aes-ecb", run(modes.ECB(), data)))
                if len(data) > 16:
                    res.append(("aes-cbc(iv=prefix)", run(modes.CBC(data[:16]), data[16:])))
            if len(data) > 16:
                res.append(("aes-ctr(iv=prefix)", run(modes.CTR(data[:16]), data[16:])))
        except ImportError:
            pass
    except Exception:
        pass
    return res


def derive_keys(ks):
    kb = ks.encode()
    yield "raw", kb
    for name, h in (("sha256", hashlib.sha256), ("md5", hashlib.md5), ("sha1", hashlib.sha1)):
        yield name, h(kb).digest()
        yield name + "-hex", h(kb).hexdigest().encode()


def try_decrypt(ct, ks):
    hits = []
    for kname, key in derive_keys(ks):
        cands = [("xor", xor(ct, key)), ("rc4", rc4(ct, key))]
        if len(key) in (16, 32):
            cands += aes_modes(ct, key)
        if len(key) == 20 or len(key) > 32:
            cands += aes_modes(ct, key[:16]) + aes_modes(ct, key[:32])
        for cname, pt in cands:
            for p in (pt, _maybe_zlib(pt)):
                if p and FLAG_RE.search(p):
                    hits.append((kname, cname, FLAG_RE.search(p).group().decode(errors="replace")))
    return hits


def _maybe_zlib(b):
    try:
        return zlib.decompress(b)
    except Exception:
        return None


def ciphertext_variants(payload):
    """Payload may carry a UDS header (e.g. 62 F1 90 ...) and/or text encoding."""
    for off in range(0, min(6, len(payload))):
        body = payload[off:]
        yield f"off{off}", body
        s = body.strip(b"\x00 \r\n")
        try:
            if re.fullmatch(rb"[0-9A-Fa-f]+", s) and len(s) % 2 == 0:
                yield f"off{off}+hex", binascii.unhexlify(s)
        except Exception:
            pass
        try:
            if re.fullmatch(rb"[A-Za-z0-9+/=_-]+", s) and len(s) >= 8:
                yield f"off{off}+b64", base64.b64decode(s + b"=" * (-len(s) % 4), altchars=b"-_" if b"-" in s or b"_" in s else None)
        except Exception:
            pass


# ----------------------------------------------------------------------- main
def fmt_variants(v):
    out = []
    if abs(v - round(v)) < 1e-9:
        out.append(str(int(round(v))))
    out += [str(int(v)), str(int(round(v))), f"{v:.1f}", f"{v:.2f}", repr(v), f"{v:g}"]
    return list(dict.fromkeys(out))


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    dbc = parse_dbc(sys.argv[1])
    frames = parse_candump(sys.argv[2])
    print(f"[*] DBC: {len(dbc)} messages, trace: {len(frames)} frames")
    for fid, m in dbc.items():
        print(f"    {fid:#05x} {m['name']}: " + ", ".join(f"{s['name']}[{s['unit']}]" for s in m["signals"]))

    # 1. find extended-session trigger(s)
    trig = [i for i, (_, fid, d) in enumerate(frames)
            if fid == 0x7DF and ((len(d) >= 3 and d[1] == 0x10 and d[2] == 0x03) or
                                 (len(d) >= 2 and d[0] == 0x10 and d[1] == 0x03))]
    if not trig:
        print("[!] no 0x7DF 10 03 frame found; 0x7DF frames:")
        for _, fid, d in frames:
            if fid == 0x7DF:
                print("   ", d.hex(" "))
        trig = [i for i, (_, fid, _) in enumerate(frames) if fid == 0x7DF][:1]
    print(f"[*] extended-session trigger at frame index(es): {trig}")

    # 2. telemetry from frames following each trigger
    def classify(name, unit):
        n = (name + " " + unit).lower()
        if "rpm" in n: return "rpm"
        if "cool" in n or "ect" in n: return "cool"
        if "speed" in n or "kmh" in n or "km/h" in n or "vss" in n: return "speed"
        return None

    payloads = isotp_messages(frames, 0x7E8)
    print(f"[*] {len(payloads)} ISO-TP message(s) on 0x7E8:")
    for idx, p in payloads:
        print(f"    line {idx}: {len(p)} bytes  {p[:48].hex(' ')}{' ...' if len(p) > 48 else ''}")
        print(f"      ascii: {p[:80]!r}")

    found = False
    for t in trig:
        tele = {}
        for _, fid, d in frames[t + 1:]:
            if fid not in dbc:
                continue
            vals = decode(dbc[fid], d)
            for s in dbc[fid]["signals"]:
                k = classify(s["name"], s["unit"])
                if k and k not in tele and s["name"] in vals:
                    tele[k] = vals[s["name"]]
            if len(tele) == 3:
                break
        print(f"[*] telemetry after trigger {t}: {tele}")
        if len(tele) < 3:
            print("[!] could not find all three signals -- check names in the DBC listing above")
            continue
        keys = [f"{r}:{c}:{s}" for r in fmt_variants(tele["rpm"])
                for c in fmt_variants(tele["cool"]) for s in fmt_variants(tele["speed"])]
        print(f"[*] primary key string: {keys[0]!r}  ({len(keys)} formatting variants)")
        for idx, p in payloads:
            if FLAG_RE.search(p):
                print(f"[+] plaintext flag in payload: {FLAG_RE.search(p).group().decode()}"); found = True
            for vname, ct in ciphertext_variants(p):
                for ks in keys:
                    for kname, cname, flag in try_decrypt(ct, ks):
                        print(f"[+] {flag}   (key={ks!r} kdf={kname} cipher={cname} payload={vname})")
                        found = True
                        break
    if not found:
        print("[-] no flag found automatically. Use the payload hex and key string above "
              "to try the cipher hinted in the challenge text / DBC comments (CM_ lines).")


if __name__ == "__main__":
    main()
