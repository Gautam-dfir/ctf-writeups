#!/usr/bin/env python3

from ast import literal_eval
from fpylll import IntegerMatrix, LLL
from math import gcd

# ============================================================
# Load
# ============================================================

with open("output.txt", "r") as f:
    C = literal_eval(f.read())

print(f"[+] Loaded {len(C)} ciphertexts")
print(f"[+] Ciphertext size: {C[0].bit_length()} bits")

# c = p*q + 2*r + b
#
# error = 2*r+b
#
# r < 2^512
# => error < 2^513

RHO = 513
SCALE = 1 << (RHO + 1)


# ============================================================
# Verify a candidate p
# ============================================================

def verify_p(p):

    if p.bit_length() != 1024:
        return False

    good = 0

    for c in C:
        e = c % p

        # e = 2*r+b
        if e >= (1 << 513):
            return False

        good += 1

    print(f"[+] Candidate passed {good}/{len(C)} samples")

    return True


# ============================================================
# Extract flag
# ============================================================

def extract(p):

    print("[+] Extracting bits...")

    bits = []

    for c in C:

        # c = p*q + 2*r + b
        #
        # c mod p = 2*r+b

        e = c % p

        b = e & 1

        bits.append(str(b))

    data = bytearray()

    for i in range(0, len(bits) - 7, 8):

        byte = int("".join(bits[i:i+8]), 2)

        data.append(byte)

    print()
    print("[+] Raw bytes:")
    print(data)

    print()
    print("[+] ASCII:")

    try:
        print(data.decode())
    except UnicodeDecodeError:
        print(data.hex())


# ============================================================
# 2-sample AGCD lattice
#
# x0 = p*q0 + r0
# x1 = p*q1 + r1
#
# B =
#
# [ 2^(rho+1)    x1 ]
# [     0       -x0 ]
#
# LLL gives a short vector containing q0.
# ============================================================

def attack_two(x0, x1):

    B = IntegerMatrix(2, 2)

    B[0, 0] = SCALE
    B[0, 1] = x1

    B[1, 0] = 0
    B[1, 1] = -x0

    print("[*] Running 2x2 LLL...")

    LLL.reduction(B)

    for i in range(2):

        v0 = int(B[i, 0])
        v1 = int(B[i, 1])

        print(f"[*] LLL vector {i}:")
        print("    v0 bits:", abs(v0).bit_length())
        print("    v1 bits:", abs(v1).bit_length())

        if v0 == 0:
            continue

        if v0 % SCALE != 0:
            continue

        q0 = abs(v0 // SCALE)

        if q0 == 0:
            continue

        print("[*] Candidate q0 bits:", q0.bit_length())

        # IMPORTANT:
        # Do NOT use:
        #
        #     x0 / q0
        #
        # because Python converts huge integers to float.
        #
        # Integer nearest division:
        p0 = (x0 + q0 // 2) // q0

        print("[*] Candidate p0 bits:", p0.bit_length())

        # Test nearby integer values
        for delta in range(-5, 6):

            p = p0 + delta

            if p <= 0:
                continue

            if p.bit_length() != 1024:
                continue

            if not is_probable_prime(p):
                continue

            print("[*] Testing candidate p:", p)

            if verify_p(p):
                return p

    return None


# ============================================================
# Miller-Rabin primality test
# ============================================================

def is_probable_prime(n):

    if n < 2:
        return False

    small = [
        2, 3, 5, 7, 11, 13, 17, 19,
        23, 29, 31, 37
    ]

    for p in small:

        if n == p:
            return True

        if n % p == 0:
            return False

    d = n - 1
    s = 0

    while d % 2 == 0:
        s += 1
        d //= 2

    # More than enough for a challenge candidate check
    bases = [
        2, 3, 5, 7, 11, 13, 17,
        19, 23, 29, 31, 37
    ]

    for a in bases:

        if a >= n:
            continue

        x = pow(a, d, n)

        if x == 1 or x == n - 1:
            continue

        for _ in range(s - 1):

            x = pow(x, 2, n)

            if x == n - 1:
                break

        else:
            return False

    return True


# ============================================================
# Try many pairs
# ============================================================

print()
print("[*] Starting AGCD attack")

p = None

# Use different pairs because one particular LLL reduction
# may not expose the desired short vector.

for i in range(min(50, len(C) - 1)):

    print(f"\n[*] Pair {i}, {i+1}")

    p = attack_two(C[0], C[i + 1])

    if p is not None:
        break


# ============================================================
# Result
# ============================================================

if p is None:

    print()
    print("[-] 2-sample lattice did not recover p.")
    print()
    print("[!] This does NOT mean the challenge is unsolvable.")
    print("[!] The parameters are in the many-sample AGCD range.")
    print("[!] Next step is the orthogonal/many-sample lattice.")

else:

    print()
    print("=" * 60)
    print("[+] SECRET PRIME p RECOVERED")
    print("=" * 60)
    print(p)
    print("=" * 60)

    extract(p)