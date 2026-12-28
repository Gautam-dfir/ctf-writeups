#!/usr/bin/env python3
"""
solve_field_logs.py - correlate the three intercepts in field_logs.zip

    pip install pillow cryptography
    python3 solve_field_logs.py field_logs.zip            # or an extracted folder

Stages (each prints its intermediate values so you can check them by hand):
  1. photo_meta.jpg     DateTimeOriginal (local) - OffsetTimeOriginal  -> UTC
  2. beacon_pings.json  3-tower 2D trilateration (x, y, distance_km)    -> (x, y)
  3. maritime_ais.csv   vessel at that UTC timestamp nearest (x, y)     -> MMSI
  4. dispatch_vault     iv + ct (hex) decrypted with keys derived from
                        MMSI / UTC / x,y  (AES-GCM, AES-CTR, ChaCha20, XOR)

Overrides if you want to plug in your own numbers for any stage:
    --utc 2025-01-01T00:00:00Z   --xy 12.3 45.6   --mmsi 123456789
    --template '{mmsi}:{utc}'    (extra key-material pattern; fields:
                                  mmsi utc epoch x y vessel serial)
"""
import argparse, csv, hashlib, itertools, json, math, os, re, string, sys, tempfile, zipfile
from datetime import datetime, timedelta, timezone


def hr(t):
    print("\n" + "=" * 70 + f"\n{t}\n" + "=" * 70)


# ---------------------------------------------------------------- inputs
def gather(src):
    if os.path.isdir(src):
        root = src
    else:
        root = tempfile.mkdtemp(prefix="field_logs_")
        with zipfile.ZipFile(src) as z:
            for m in z.infolist():
                base = os.path.basename(m.filename)
                if m.is_dir() or not base or base.startswith("._"):
                    continue
                with z.open(m) as a, open(os.path.join(root, base), "wb") as b:
                    b.write(a.read())
        print(f"[*] extracted to {root}")
    f = lambda n: os.path.join(root, n)
    return f("photo_meta.jpg"), f("beacon_pings.json"), f("maritime_ais.csv")


DT_RE = re.compile(r"(\d{4})[:\-/](\d{2})[:\-/](\d{2})[ T](\d{2}):(\d{2})(?::(\d{2}))?")


def parse_offset(s):
    s = s.strip().replace(" ", "")
    if s.upper() == "Z":
        return timedelta(0)
    m = re.fullmatch(r"([+-])(\d{1,2})(?::?(\d{2}))?", s)
    if not m:
        raise ValueError(f"bad offset {s!r}")
    sign = -1 if m.group(1) == "-" else 1
    return sign * timedelta(hours=int(m.group(2)), minutes=int(m.group(3) or 0))


def parse_utc(s):
    s = s.strip()
    if re.fullmatch(r"\d{9,13}(\.\d+)?", s):
        v = float(s)
        return datetime.fromtimestamp(v / 1000 if v > 1e11 else v, timezone.utc)
    m = DT_RE.search(s)
    y, mo, d, h, mi, se = (int(g or 0) for g in m.groups())
    dt = datetime(y, mo, d, h, mi, se)
    tail = s[m.end():].strip()
    tail = re.sub(r"^\.\d+", "", tail).strip()
    off = parse_offset(tail) if re.fullmatch(r"Z|[+-]\d{1,2}(:?\d{2})?", tail) else timedelta(0)
    return (dt - off).replace(tzinfo=timezone.utc)


# ---------------------------------------------------------------- stage 1
def stage1(path, forced_offset=None):
    hr("STAGE 1 - camera EXIF -> UTC")
    from PIL import Image, ExifTags
    ex = Image.open(path).getexif()
    tags = {}
    for ifd in (ex, ex.get_ifd(0x8769)):          # IFD0 and Exif sub-IFD
        for k, v in ifd.items():
            tags.setdefault(ExifTags.TAGS.get(k, hex(k)), v)
    for k, v in tags.items():
        if isinstance(v, bytes):
            v = v.lstrip(b"ASCII\0").decode("utf-8", "replace")
        print(f"    {k:22s} {v}")

    local = next(tags[k] for k in ("DateTimeOriginal", "DateTimeDigitized", "DateTime") if k in tags)
    off_s = forced_offset or next((tags[k] for k in ("OffsetTimeOriginal", "OffsetTime",
                                                     "OffsetTimeDigitized") if k in tags), None)
    if off_s is None:
        print("[!] no OffsetTime* tag - assuming +00:00 (use --offset to force one)")
        off_s = "+00:00"
    m = DT_RE.search(local)
    y, mo, d, h, mi, se = (int(g or 0) for g in m.groups())
    local_dt = datetime(y, mo, d, h, mi, se)
    utc = (local_dt - parse_offset(off_s)).replace(tzinfo=timezone.utc)
    print(f"\n    local {local_dt}  offset {off_s}  ->  UTC {utc:%Y-%m-%dT%H:%M:%SZ}")
    return utc, tags


# ---------------------------------------------------------------- stage 2
def trilaterate(pts):
    """pts: [(x, y, r)]; linearised least squares, then Gauss-Newton polish."""
    x0, y0, r0 = pts[0]
    A, b = [], []
    for xi, yi, ri in pts[1:]:
        A.append((2 * (xi - x0), 2 * (yi - y0)))
        b.append(r0 * r0 - ri * ri + xi * xi - x0 * x0 + yi * yi - y0 * y0)
    a11 = sum(a[0] * a[0] for a in A); a12 = sum(a[0] * a[1] for a in A)
    a22 = sum(a[1] * a[1] for a in A)
    b1 = sum(a[0] * v for a, v in zip(A, b)); b2 = sum(a[1] * v for a, v in zip(A, b))
    det = a11 * a22 - a12 * a12
    if abs(det) < 1e-12:
        sys.exit("[x] towers are collinear - no unique 2D fix")
    lin = ((a22 * b1 - a12 * b2) / det, (a11 * b2 - a12 * b1) / det)
    x, y = lin
    for _ in range(100):
        h11 = h12 = h22 = g1 = g2 = 0.0
        for xi, yi, ri in pts:
            dx, dy = x - xi, y - yi
            dd = math.hypot(dx, dy) or 1e-12
            jx, jy, res = dx / dd, dy / dd, dd - ri
            h11 += jx * jx; h12 += jx * jy; h22 += jy * jy; g1 += jx * res; g2 += jy * res
        dt = h11 * h22 - h12 * h12
        if abs(dt) < 1e-15:
            break
        sx, sy = (h22 * g1 - h12 * g2) / dt, (h11 * g2 - h12 * g1) / dt
        x, y = x - sx, y - sy
        if math.hypot(sx, sy) < 1e-12:
            break
    return lin, (x, y)


def stage2(J):
    hr("STAGE 2 - 3-tower trilateration")
    pts = []
    for t in J["towers"]:
        r = float(t.get("distance_km", t.get("distance", t.get("range"))))
        pts.append((float(t["x"]), float(t["y"]), r))
        print(f"    {t.get('id', '?'):12s} x={t['x']:<10} y={t['y']:<10} r={r}")
    lin, fit = trilaterate(pts)
    print(f"\n    linear solve      : x={lin[0]:.6f}  y={lin[1]:.6f}")
    print(f"    least-squares fit : x={fit[0]:.6f}  y={fit[1]:.6f}")
    for (xi, yi, ri), tid in zip(pts, (t.get("id") for t in J["towers"])):
        print(f"    residual {tid}: {math.hypot(fit[0]-xi, fit[1]-yi) - ri:+.6f}")
    return fit, lin


# ---------------------------------------------------------------- stage 3
def stage3(path, utc, xy):
    hr("STAGE 3 - AIS match at UTC")
    rows = list(csv.DictReader(open(path, newline="", encoding="utf-8-sig")))
    recs = []
    for r in rows:
        try:
            t = parse_utc(r["timestamp_utc"])
            recs.append((r, t, float(r["x_km"]), float(r["y_km"])))
        except (KeyError, ValueError, AttributeError):
            pass
    print(f"    {len(recs)} usable AIS rows")
    key = lambda rec: (abs((rec[1] - utc).total_seconds()),
                       math.hypot(rec[2] - xy[0], rec[3] - xy[1]))
    recs.sort(key=key)
    print(f"    {'dt(s)':>7} {'dist':>9}  row")
    for rec in recs[:8]:
        dt, dist = key(rec)
        print(f"    {dt:7.0f} {dist:9.4f}  {dict(rec[0])}")
    best = recs[0]
    dt, dist = key(best)
    if dt > 0:
        print(f"[!] no AIS row exactly at UTC; closest is {dt:.0f}s away - check stage 1")
    same_t = [r for r in recs if abs((r[1] - utc).total_seconds()) == dt]
    if len(same_t) > 1:
        d2 = math.hypot(same_t[1][2] - xy[0], same_t[1][3] - xy[1])
        print(f"    {len(same_t)} vessels at that time; runner-up is {d2:.4f} away vs {dist:.4f}")
    print(f"\n    -> MMSI {best[0]['mmsi']}  ({best[0].get('vessel_name', '')})")
    return best[0]["mmsi"].strip(), best[0].get("vessel_name", "").strip()


# ---------------------------------------------------------------- stage 4
FLAG_RE = re.compile(r"[A-Za-z0-9_\-]{2,24}\{[^{}\s]{2,200}\}")


def utc_variants(u):
    return list(dict.fromkeys([
        u.strftime("%Y-%m-%dT%H:%M:%SZ"), u.strftime("%Y-%m-%dT%H:%M:%S"),
        u.strftime("%Y-%m-%dT%H:%M:%S+00:00"), u.strftime("%Y-%m-%d %H:%M:%S"),
        u.strftime("%Y:%m:%d %H:%M:%S"), u.strftime("%Y%m%d%H%M%S"),
        u.strftime("%Y%m%dT%H%M%SZ"), str(int(u.timestamp())),
        u.strftime("%Y-%m-%dT%H:%M:%S.000Z"), u.strftime("%Y-%m-%d %H:%M:%S UTC"),
        u.strftime("%H:%M:%S"), u.strftime("%H%M%S")]))


def num_variants(v):
    out = [str(int(round(v)))] if abs(v - round(v)) < 1e-6 else []
    out += [f"{v:.{k}f}" for k in (0, 1, 2, 3, 4, 6)] + [repr(round(v, 6))]
    return list(dict.fromkeys(out))


def materials(mmsi, utc, xys, vessel, serial, templates):
    uv = utc_variants(utc)
    xyv = []
    for x, y in xys:
        xyv += list(zip(num_variants(x), num_variants(y)))
    xyv = list(dict.fromkeys(xyv))
    epoch = str(int(utc.timestamp()))
    seen = set()

    def emit(s):
        if s not in seen:
            seen.add(s)
            return True
        return False

    for tpl in templates:
        names = {f for _, f, _, _ in string.Formatter().parse(tpl) if f}
        for u in (uv if names & {"utc"} else uv[:1]):
            for xs, ys in (xyv if names & {"x", "y"} else xyv[:1]):
                try:
                    s = tpl.format(mmsi=mmsi, utc=u, epoch=epoch, x=xs, y=ys,
                                   vessel=vessel, serial=serial)
                except (KeyError, IndexError, ValueError):
                    continue
                if emit(s):
                    yield s
    seps = [":", "|", "_", "-", ",", "", " ", ";", "/"]
    M, X, Y = "M", "X", "Y"
    orders = [[M], [M, "U"], ["U", M], ["U"], [M, X, Y], [X, Y], [M, "U", X, Y],
              [M, X, Y, "U"], ["U", M, X, Y], [X, Y, M], ["U", X, Y], [X, Y, "U"],
              [X, Y, M, "U"], ["U", X, Y, M], [M, "V"], ["V"], [M, "V", "U"], ["S"],
              [M, "S"], ["S", "U"], [M, "U", "S"]]
    for order in orders:
        u_iter = uv if "U" in order else [None]
        xy_iter = xyv if X in order else [(None, None)]
        for sep in seps:
            for u in u_iter:
                for xs, ys in xy_iter:
                    val = {M: mmsi, "U": u, X: xs, Y: ys, "V": vessel, "S": serial}
                    s = sep.join(val[k] for k in order)
                    if emit(s):
                        yield s
    for s in [mmsi + "".join(p) for p in itertools.permutations([uv[0]])]:
        if emit(s):
            yield s


def derive_keys(mat):
    b = mat.encode()
    s256 = hashlib.sha256(b).digest()
    ks = [("sha256", s256), ("sha256[:16]", s256[:16]), ("md5", hashlib.md5(b).digest()),
          ("sha1[:16]", hashlib.sha1(b).digest()[:16]),
          ("sha256hex[:32]", hashlib.sha256(b).hexdigest()[:32].encode()),
          ("sha256hex[:16]", hashlib.sha256(b).hexdigest()[:16].encode()),
          ("blake2b-32", hashlib.blake2b(b, digest_size=32).digest())]
    if len(b) <= 32:
        for n in (16, 24, 32):
            if len(b) <= n:
                ks.append((f"raw-pad{n}", b.ljust(n, b"\0")))
                break
    return ks


def plausible(pt):
    try:
        s = pt.decode("utf-8")
    except UnicodeDecodeError:
        return None
    if not s:
        return None
    ok = sum(c.isprintable() or c in "\r\n\t" for c in s) / len(s)
    return s if ok >= 0.97 else None


def stage4(J, mmsi, utc, xys, vessel, serial, templates, exhaustive):
    hr("STAGE 4 - decrypt dispatch_vault")
    try:
        from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    except ImportError:
        sys.exit("[x] pip install cryptography")
    v = J["dispatch_vault"]
    iv, ct = bytes.fromhex(v["iv"]), bytes.fromhex(v["ct"])
    print(f"    iv {len(iv)} bytes, ct {len(ct)} bytes  "
          f"(12-byte nonce + 16-byte tag -> AES-GCM is the first guess)")
    other = {k: x for k, x in v.items() if k not in ("iv", "ct")}
    if other:
        print(f"    extra vault fields: {other}")
    aads = [None, mmsi.encode()]

    def attempts(key):
        L = len(key)
        if L in (16, 24, 32):
            for aad in aads:
                for body, tag, lay in ((ct[:-16], ct[-16:], "ct|tag"), (ct[16:], ct[:16], "tag|ct")):
                    try:
                        yield f"AES-GCM {lay} aad={aad}", AESGCM(key).decrypt(iv, body + tag, aad), True
                    except Exception:
                        pass
            for ctr0 in (0, 1, 2):
                d = Cipher(algorithms.AES(key), modes.CTR(iv + ctr0.to_bytes(4, "big"))).decryptor()
                yield f"AES-CTR ctr0={ctr0}", d.update(ct) + d.finalize(), False
        if L == 32:
            try:
                yield "ChaCha20-Poly1305", ChaCha20Poly1305(key).decrypt(iv, ct, None), True
            except Exception:
                pass
        yield "XOR", bytes(c ^ key[i % L] for i, c in enumerate(ct)), False

    hits, n = [], 0
    for mat in materials(mmsi, utc, xys, vessel, serial, templates):
        for kname, key in derive_keys(mat):
            for scheme, pt, authed in attempts(key):
                n += 1
                s = plausible(pt)
                if s is None:
                    continue
                score = (10 if authed else 0) + (5 if FLAG_RE.search(s) else 0)
                hits.append((score, mat, kname, scheme, s))
                if authed and not exhaustive:
                    print(f"    tried {n} combos")
                    return report(hits)
    print(f"    tried {n} combos")
    return report(hits)


def report(hits):
    if not hits:
        print("[!] nothing decrypted. Re-check stages 1-3, then add patterns with\n"
              "    --template '...'  (fields: {mmsi} {utc} {epoch} {x} {y} {vessel} {serial})")
        return None
    hits.sort(key=lambda h: -h[0])
    for score, mat, kname, scheme, s in hits[:5]:
        tag = "AUTHENTICATED" if score >= 10 else "unverified"
        print(f"\n    [{tag}] key material: {mat!r}\n      kdf: {kname}   cipher: {scheme}\n"
              f"      plaintext: {s}")
    return hits[0]


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src", help="field_logs.zip or the folder it was extracted to")
    ap.add_argument("--offset", help="force camera UTC offset, e.g. +05:30")
    ap.add_argument("--utc"); ap.add_argument("--mmsi")
    ap.add_argument("--xy", nargs=2, type=float, metavar=("X", "Y"))
    ap.add_argument("--template", action="append", default=[])
    ap.add_argument("--exhaustive", action="store_true", help="keep going after a verified hit")
    a = ap.parse_args()

    jpg, js, csvp = gather(a.src)
    J = json.load(open(js))
    if a.utc:
        utc, tags = parse_utc(a.utc), {}
    else:
        utc, tags = stage1(jpg, a.offset)
    if a.xy:
        xys = [tuple(a.xy)]
    else:
        fit, lin = stage2(J)
        xys = [fit, lin]
    if a.mmsi:
        mmsi, vessel = a.mmsi, ""
    else:
        mmsi, vessel = stage3(csvp, utc, xys[0])
    serial = str(tags.get("BodySerialNumber", ""))
    stage4(J, mmsi, utc, xys, vessel, serial, a.template, a.exhaustive)

    hr("SUMMARY")
    print(f"    UTC   : {utc:%Y-%m-%dT%H:%M:%SZ}")
    print(f"    (x,y) : ({xys[0][0]:.4f}, {xys[0][1]:.4f})")
    print(f"    MMSI  : {mmsi}")


if __name__ == "__main__":
    main()
