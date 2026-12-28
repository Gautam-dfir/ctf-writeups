---
title: "Board of Directors"
ctf: "bi0sCTF (via Madras)"
date: 2026-12-05
category: crypto
difficulty: medium
points: unknown
flag_format: "bi0sCTF{[a-zA-Z0-9_]+}"
author: "unknown"
---

# Board of Directors

## Summary

This is a threshold ElGamal/TDH2-style scheme (eprint 2025/279, "A construction") with t = 5 of N = 10. The Chaum-Pedersen proof attached to each decryption share uses nonces from a **23-byte HKDF output (184 bits)**, while q is 256 bits. That leaks 72 bits per share, so a hidden-number lattice recovers every key share. With all shares known, we forge the 5th decryption share the server never gives us.

## Solution

### Step 1: Spot the biased nonces

- Each appeal returns only t-1 = 4 shares `Wi = xi*R + zi*S` (S depends on the appeal's decryption context). `unanimous_approval` needs at least 5 valid shares for the *latest* context, and the ciphertext is never printed.
- In `dkg.blinders()`, `HKDF(seed, 23, ...)` makes `xi', zi' < 2^184`. Every vote publishes `xi'' = xi' + ei*xi mod q` and `zi'' = zi' + ei*zi mod q`, together with `ei`.
- All `xi = f(i+1)` lie on one degree-4 polynomial with `f(0) = x`, and all `zi = g(i+1)` with `g(0) = 0`. So the 10 appeals × 4 votes = 40 samples give one HNP with 5 unknowns (4 for g). That's 40 × 72 = 2880 leaked bits against 1280 unknown bits, and a single LLL on a 46-dimensional lattice solves it.

### Step 2: Recover R, S and forge the 5th share

- For two honest votes `a, b` of the final appeal: `R = (zb*Wa - za*Wb)/(xa*zb - xb*za)` and `S = (xa*Wb - xb*Wa)/(xa*zb - xb*za)`. The script checks this by re-verifying all four honest proofs.
- For a party index missing from that appeal, compute `Wk = xk*R + zk*S` with a correct Fiat-Shamir proof (`str()` of fastecdsa points, exactly as the server hashes them). Submit 4 honest + 1 forged share. The query budget is 10 appeals + 1 approval = 11 of 12.

The full solve script is in `board_of_directors-solve.py` (needs `fpylll`, `fastecdsa`):

```python
#!/usr/bin/env python3
"""
Board of Directors (bi0sCTF) - solve script.

Bug: dkg.blinders() derives the proof nonces xi', zi' from a 23-byte HKDF output,
so they are < 2^184 while q ~ 2^256. Every published vote leaks
    xi'' = xi' + ei*xi (mod q),  xi' < 2^184
-> a hidden number problem. All xi = f(i+1) for one degree-4 polynomial f with
f(0) = x (and zi = g(i+1), g(0) = 0), so the 40 votes from 10 appeals form a
single lattice with 5 (resp. 4) unknowns.

With every (xi, zi) known, two honest votes of the last appeal give
R and S (Wi = xi*R + zi*S), so we can forge a valid 5th decryption share
and have the server decrypt the CEO token for us.

usage:  python exploit.py HOST PORT
        python exploit.py --local /path/to/src     (runs chall.py as a subprocess)
"""
import json, socket, subprocess, sys
from hashlib import sha256
from secrets import randbelow
from fpylll import IntegerMatrix, LLL
from fastecdsa.curve import P256
from fastecdsa.point import Point

G, q = P256.G, P256.q
N, T = 10, 5
BLIND_BITS = 23 * 8  # HKDF output length in blinders()


# ---------------------------------------------------------------- transport
class Remote:
    def __init__(self, host, port):
        self.s = socket.create_connection((host, port))
        self.f = self.s.makefile("rw")

    def ask(self, obj):
        self.f.write(json.dumps(obj) + "\n"); self.f.flush()
        line = self.f.readline()
        if not line:
            raise EOFError("server closed connection")
        return json.loads(line)


class Local(Remote):
    def __init__(self, srcdir):
        self.p = subprocess.Popen([sys.executable, "-u", "chall.py"], cwd=srcdir, text=True,
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        self.f = None

    def ask(self, obj):
        self.p.stdin.write(json.dumps(obj) + "\n"); self.p.stdin.flush()
        line = self.p.stdout.readline()
        if not line:
            raise EOFError("process exited")
        return json.loads(line)


# ---------------------------------------------------------------- lattice
def hnp_poly(samples, powers):
    """samples: list of (u, e, s) with s - e*sum_j a_j*u^j  in [0, 2^BLIND_BITS) mod q.
    powers: exponents j of the unknown coefficients a_j. Returns {j: a_j}."""
    m, n = len(samples), len(powers)
    B = 1 << BLIND_BITS
    W = q >> BLIND_BITS           # scale sample columns up to ~q
    M = q                         # embedding constant
    d = m + n + 1
    A = IntegerMatrix(d, d)
    for k in range(m):
        A[k, k] = q * W
    for jj, j in enumerate(powers):
        for k, (u, e, s) in enumerate(samples):
            A[m + jj, k] = (-e * pow(u, j, q)) % q * W
        A[m + jj, m + jj] = 1
    for k, (u, e, s) in enumerate(samples):
        A[d - 1, k] = (s - B // 2) * W   # centre the unknown nonce
    A[d - 1, d - 1] = M
    LLL.reduction(A)
    for r in range(d):
        row = [A[r, c] for c in range(d)]
        if abs(row[-1]) != M:
            continue
        sgn = 1 if row[-1] == M else -1
        coeffs = {j: (sgn * row[m + jj]) % q for jj, j in enumerate(powers)}
        ok = all(
            (s - e * sum(coeffs[j] * pow(u, j, q) for j in powers)) % q < B
            for u, e, s in samples
        )
        if ok:
            return coeffs
    raise RuntimeError("lattice did not yield a consistent solution")


# ---------------------------------------------------------------- forging
def pt(v):
    return Point(v[0], v[1], curve=P256)


def proof_hash(S, Xi, Zi, Wi, Xp, Zp, Wp):
    return int.from_bytes(sha256(str((S, Xi, Zi, Wi, Xp, Zp, Wp)).encode()).digest()) % q


def forge_share(i, xi, zi, R, S):
    Wi = xi * R + zi * S
    xp, zp = randbelow(q), randbelow(q)        # honest-size nonces this time
    ei = proof_hash(S, xi * G, zi * G, Wi, xp * G, zp * G, xp * R + zp * S)
    return {"i": i, "share": {"Wi": [Wi.x, Wi.y], "ei": ei,
                              "xi_pprime": (xp + ei * xi) % q,
                              "zi_pprime": (zp + ei * zi) % q}}


def check_share(v, xi, zi, R, S):
    sh = v["share"]; W = pt(sh["Wi"]); e = sh["ei"]
    Xi, Zi = xi * G, zi * G
    Xp = sh["xi_pprime"] * G - e * Xi
    Zp = sh["zi_pprime"] * G - e * Zi
    Wp = sh["xi_pprime"] * R + sh["zi_pprime"] * S - e * W
    return proof_hash(S, Xi, Zi, W, Xp, Zp, Wp) == e


# ---------------------------------------------------------------- main
def main():
    io = Local(sys.argv[2]) if sys.argv[1] == "--local" else Remote(sys.argv[1], int(sys.argv[2]))

    appeals = []
    for a in range(1, 11):                     # queries 1..10
        r = io.ask({"option": "request_board_appeal"})
        appeals.append(r["votes"])
        print(f"[*] appeal {a:2}: parties {[v['i'] for v in r['votes']]}")

    votes = [v for ap in appeals for v in ap]
    xs = [(v["i"] + 1, v["share"]["ei"], v["share"]["xi_pprime"]) for v in votes]
    zs = [(v["i"] + 1, v["share"]["ei"], v["share"]["zi_pprime"]) for v in votes]

    fx = hnp_poly(xs, range(T))                # f(u) = a0 + a1 u + ... + a4 u^4, a0 = x
    gz = hnp_poly(zs, range(1, T))             # g(u) = c1 u + ... + c4 u^4, g(0) = 0
    xi = {i: sum(fx[j] * pow(i + 1, j, q) for j in fx) % q for i in range(N)}
    zi = {i: sum(gz[j] * pow(i + 1, j, q) for j in gz) % q for i in range(N)}
    print(f"[+] recovered master key x = {hex(fx[0])}")

    # R, S for the final decryption context (BoardAppeal10) from two honest votes
    last = appeals[-1]
    (a, Wa), (b, Wb) = [(v["i"], pt(v["share"]["Wi"])) for v in last[:2]]
    det_inv = pow(xi[a] * zi[b] - xi[b] * zi[a], -1, q)
    R = ((zi[b] * Wa) - (zi[a] * Wb)) * det_inv
    S = ((xi[a] * Wb) - (xi[b] * Wa)) * det_inv
    assert all(check_share(v, xi[v["i"]], zi[v["i"]], R, S) for v in last), "R/S check failed"
    print("[+] derived R and S; all honest votes of appeal 10 re-verify")

    used = {v["i"] for v in last}
    extra = next(i for i in range(N) if i not in used)
    forged = forge_share(extra, xi[extra], zi[extra], R, S)
    assert check_share(forged, xi[extra], zi[extra], R, S)
    print(f"[+] forged a valid share for party {extra}")

    r = io.ask({"option": "unanimous_approval", "decryption_shares": last + [forged]})  # query 11
    print("[+] server:", r)


if __name__ == "__main__":
    main()
```

Output against the remote:

```text
[*] appeal 10: parties [1, 3, 6, 4]
[+] recovered master key x = 0x3bb3a508484cc2100cce6c78d4f6c212abb787ab3572a9b9fa0ca8386c36198b
[+] derived R and S; all honest votes of appeal 10 re-verify
[+] forged a valid share for party 0
[+] server: {'decrypted_token': 'bi0sCTF{1_ju5t_h0p3_7h1s_ch4l1_w4s_3nj0y4b13_4t_7h3_l3a5t}'}
```

Fix: nonces for Fiat-Shamir proofs must be uniform mod q (`randbelow(q)`), not a 184-bit HKDF output.

## Flag

```text
bi0sCTF{1_ju5t_h0p3_7h1s_ch4l1_w4s_3nj0y4b13_4t_7h3_l3a5t}
```
