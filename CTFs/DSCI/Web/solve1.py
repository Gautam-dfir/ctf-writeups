#!/usr/bin/env python3
"""
Rodeo CI build 8841 – recover the masked deploy credential.

  python3 ci_solve.py ci-bundle.tar.gz

- extracts the bundle (and nested tar/zip/gz inside the runner cache)
- shows the pipeline definition, the steps that touch the secret, and the
  checksum line from the verification stage
- hunts for the secret in every common masking bypass:
    plain, base64 (std/url, also split/wrapped), hex, reversed, rot13,
    url-encoding, \\x / \\u escapes, char-per-line / spaced-out, gzip/zlib blobs
- every candidate is checked against all hashes seen in the logs
  (md5/sha1/sha224/sha256/sha384/sha512, with and without trailing newline)
"""
import base64, binascii, codecs, gzip, hashlib, io, os, re, sys, tarfile, zipfile, zlib
from urllib.parse import unquote

OUT = "ci_extract"
FLAG = re.compile(r"ctf7\{[\x21-\x7c\x7e]{1,200}?\}")
HEXHASH = re.compile(r"\b([0-9a-fA-F]{32}|[0-9a-fA-F]{40}|[0-9a-fA-F]{56}|[0-9a-fA-F]{64}|[0-9a-fA-F]{96}|[0-9a-fA-F]{128})\b")


def extract(path, dest):
    os.makedirs(dest, exist_ok=True)
    try:
        if tarfile.is_tarfile(path):
            with tarfile.open(path) as t:
                for m in t.getmembers():
                    if m.name.startswith("/") or ".." in m.name.split("/"):
                        continue
                    t.extract(m, dest, filter="data") if hasattr(tarfile, "data_filter") else t.extract(m, dest)
            return True
        if zipfile.is_zipfile(path):
            with zipfile.ZipFile(path) as z:
                for n in z.namelist():
                    if not (n.startswith("/") or ".." in n.split("/")):
                        z.extract(n, dest)
            return True
        raw = open(path, "rb").read()
        if raw[:2] == b"\x1f\x8b":
            data = gzip.decompress(raw)
            out = os.path.join(dest, os.path.basename(path).rsplit(".", 1)[0])
            open(out, "wb").write(data)
            if tarfile.is_tarfile(out) or zipfile.is_zipfile(out):
                extract(out, out + "_x")
            return True
    except Exception as e:
        print(f"[!] extract {path}: {e}")
    return False


def all_files(root):
    for d, _, fs in os.walk(root):
        for f in fs:
            yield os.path.join(d, f)


def decodings(text):
    """yield (label, decoded_text) for many encodings found inside text"""
    yield "plain", text
    # base64 (allow line wrapping)
    joined = re.sub(r"\s+", "", text)
    for blob in set(re.findall(r"[A-Za-z0-9+/_-]{12,}={0,2}", text)) | set(re.findall(r"[A-Za-z0-9+/_-]{24,}={0,2}", joined)):
        for f in (base64.b64decode, base64.urlsafe_b64decode):
            try:
                d = f(blob + "=" * (-len(blob) % 4))
            except Exception:
                continue
            for dd in (d, _unz(d)):
                if dd and sum(32 <= c < 127 for c in dd) > 0.8 * len(dd):
                    yield "base64", dd.decode("latin-1")
    for blob in set(re.findall(r"(?:[0-9a-fA-F]{2}[\s:]?){8,}", text)):
        try:
            d = binascii.unhexlify(re.sub(r"[\s:]", "", blob))
            yield "hex", d.decode("latin-1")
            yield "hex+rev", d[::-1].decode("latin-1")
        except Exception:
            pass
    yield "reversed", text[::-1]
    yield "rot13", codecs.decode(text, "rot13")
    if "%" in text:
        yield "urlenc", unquote(text)
    if "\\x" in text or "\\u" in text:
        try:
            yield "escapes", codecs.decode(text, "unicode_escape")
        except Exception:
            pass
    # one char per line (e.g. `echo $SECRET | fold -w1`) or spaced-out chars
    lines = [re.sub(r"^.*?\]\s*|^\S+\s+\|\s*", "", l).strip() for l in text.splitlines()]
    singles = "".join(l for l in lines if len(l) == 1)
    if len(singles) > 6:
        yield "char-per-line", singles
    yield "despaced", re.sub(r"(?<=\S) (?=\S)", "", text)
    yield "no-separators", re.sub(r"[\s,.\-_|]", "", text)


def _unz(b):
    for f in (zlib.decompress, gzip.decompress, lambda x: zlib.decompress(x, -15)):
        try:
            return f(b)
        except Exception:
            pass
    return None


def hash_match(cand, hashes):
    hits = []
    for v in {cand, cand + "\n"}:
        b = v.encode()
        for alg in ("md5", "sha1", "sha224", "sha256", "sha384", "sha512"):
            if hashlib.new(alg, b).hexdigest() in hashes:
                hits.append(alg + (" (+\\n)" if v.endswith("\n") else ""))
    return hits


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "ci-bundle.tar.gz"
    extract(src, OUT)
    # nested archives (runner cache)
    for _ in range(3):
        for f in list(all_files(OUT)):
            if re.search(r"\.(tar|tgz|tar\.gz|zip|gz)$", f) and not os.path.exists(f + "_x"):
                extract(f, f + "_x")

    files = sorted(all_files(OUT))
    print("[*] files:")
    for f in files:
        print(f"    {os.path.getsize(f):8d}  {f}")

    texts, hashes = {}, set()
    for f in files:
        raw = open(f, "rb").read()
        if raw[:2] == b"\x1f\x8b" or raw[:2] in (b"\x78\x9c", b"\x78\x01", b"\x78\xda"):
            raw = _unz(raw) or raw
        t = raw.decode("utf-8", "replace")
        texts[f] = t
        for line in t.splitlines():
            if re.search(r"(?i)sha|md5|checksum|digest|hash|verif", line):
                for h in HEXHASH.findall(line):
                    hashes.add(h.lower())
            if re.search(r"(?i)\*\*\*|mask|secret|token|deploy|cred|password|DEPLOY_|STOREFRONT", line):
                pass
    print("\n[*] checksum lines:")
    for f, t in texts.items():
        for l in t.splitlines():
            if re.search(r"(?i)sha\d*|md5|checksum|digest", l):
                print(f"    {os.path.relpath(f, OUT)}: {l.strip()[:200]}")
    print(f"[*] hashes collected: {len(hashes)}")

    print("\n[*] secret-related lines (masking, env, echo, set -x):")
    for f, t in texts.items():
        for l in t.splitlines():
            if re.search(r"(?i)\*\*\*|\[MASKED\]|secret|token|deploy_|storefront|credential|base64|xxd|od -|rev\b|fold|printf|set -x|\+ ", l):
                print(f"    {os.path.relpath(f, OUT)}: {l.strip()[:200]}")

    print("\n[*] hunting...")
    cands = {}
    for f, t in texts.items():
        for label, d in decodings(t):
            for m in FLAG.findall(d):
                cands.setdefault(m, set()).add(f"{os.path.relpath(f, OUT)}:{label}")
    # also look for flags split across lines: ctf7{ ... } joined over all text
    allt = "\n".join(texts.values())
    for m in FLAG.findall(re.sub(r"\s+", "", allt)):
        cands.setdefault(m, set()).add("joined-whitespace")

    if not cands:
        print("[-] no ctf7{...} candidate found. Look at the secret-related lines above;"
              " paste them to me.")
        return
    best = None
    for c, where in sorted(cands.items()):
        hm = hash_match(c, hashes)
        tag = f"  <== VERIFIED {hm}" if hm else ""
        print(f"  {c}   [{', '.join(sorted(where))[:120]}]{tag}")
        if hm:
            best = c
    if best:
        print(f"\n[+] FLAG: {best}")
    else:
        print("\n[!] candidates found but none matches a logged checksum — likely decoys; "
              "compare with the verification stage hash manually.")


if __name__ == "__main__":
    main()
