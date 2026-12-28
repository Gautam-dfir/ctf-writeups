#!/usr/bin/env python3
"""
RSA LSB (parity) oracle attack.

The server tells us the parity of Dec(c') for any c'. Multiplying the
ciphertext by 2^e doubles the plaintext mod n, so each query tells us
whether 2*x mod n wrapped around n (odd) or not (even), i.e. which half
of the current interval the plaintext lies in. ~log2(n) queries recover m.

Usage:
    python3 solve.py challenge.json [--url http://host:port]
"""
import argparse
import json
import sys
import time

import requests

DEFAULT_URL = "http://l-3c65527a81594ab2-8080.c3a73070.tb7.in"


def make_oracle(base_url):
    s = requests.Session()
    endpoint = base_url.rstrip("/") + "/parity"

    def oracle(c):
        for attempt in range(10):
            try:
                r = s.post(endpoint, json={"c": c}, timeout=15)
                r.raise_for_status()
                return int(r.json()["lsb"])
            except Exception as ex:  # network hiccup / rate limit
                print(f"\n[!] query failed ({ex}), retry {attempt + 1}", file=sys.stderr)
                time.sleep(1 + attempt)
        raise RuntimeError("oracle unreachable")

    return oracle


def lsb_attack(n, e, c, oracle, verbose=True):
    K = n.bit_length()
    two_e = pow(2, e, n)
    cur = c
    a = 0  # invariant: m in [a*n/2^i, (a+1)*n/2^i)
    for i in range(1, K + 1):
        cur = (cur * two_e) % n
        bit = oracle(cur)
        a = 2 * a + bit
        if verbose and (i % 16 == 0 or i == K):
            hi = ((a + 1) * n) >> i
            preview = hi.to_bytes((hi.bit_length() + 7) // 8 or 1, "big")
            print(f"\r[{i:4d}/{K}] {preview[-48:]!r}", end="", flush=True)
    if verbose:
        print()
    # Interval width is now < 1; check candidates around the upper bound.
    hi = ((a + 1) * n) >> K
    for m in (hi, hi - 1, hi + 1, (a * n) >> K):
        if pow(m, e, n) == c:
            return m
    return hi


def to_bytes(m):
    return m.to_bytes((m.bit_length() + 7) // 8, "big")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json_file")
    ap.add_argument("--url", default=DEFAULT_URL)
    args = ap.parse_args()

    with open(args.json_file) as f:
        d = json.load(f)
    n, e, c = int(d["n"]), int(d["e"]), int(d["c"])

    oracle = make_oracle(args.url)
    # sanity check: parity of the original ciphertext
    print(f"[*] n is {n.bit_length()} bits, lsb(m) = {oracle(c)}")

    m = lsb_attack(n, e, c, oracle)
    print(f"[+] m = {m}")
    print(f"[+] verified: {pow(m, e, n) == c}")
    raw = to_bytes(m)
    print(f"[+] bytes: {raw!r}")
    # strip possible PKCS#1 v1.5 padding (00 02 ... 00 msg)
    if b"\x00" in raw[1:]:
        stripped = raw[raw.index(b"\x00", 1) + 1:]
        print(f"[+] after padding strip: {stripped!r}")


if __name__ == "__main__":
    main()