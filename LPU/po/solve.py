from hashlib import sha256

# =========================
# secp256k1 parameters
# =========================

P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
A = 0
B = 7

N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141

G = (
    0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
    0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
)

Q = (
    0x9228026A997EBD23250C383FAB6277FEB034115A880A7030B75AEC301FCD067E,
    0xD27F170D9CEA2DB5166B079184A36C1DB23FBBB77965443D288C389FC05AD525
)

# =========================
# Messages / signatures
# =========================

m1 = b"AUTH-LOG:2026-08-15T09:00:00Z:hub-04:pairing-approved"
m2 = b"AUTH-LOG:2026-08-15T09:04:00Z:hub-07:pairing-approved"

r = 0x67A7164F30EC44F0BF61DA763122F7E43D153789ABAA32EE12E5154DA1B82CDE

s1 = 0x85A03B1B32769B9A2460694C586B40BA0EE8D2C47839295620C35C00677EB19A
s2 = 0xAB094DC072FDA3AD3A93B6B487656DAAC1E5B59D72B2D8F68776B59C428D0FDB


# =========================
# EC arithmetic
# =========================

INF = None


def inverse_mod(x, m):
    return pow(x % m, -1, m)


def point_add(P1, P2):
    if P1 is None:
        return P2

    if P2 is None:
        return P1

    x1, y1 = P1
    x2, y2 = P2

    if x1 == x2 and (y1 + y2) % P == 0:
        return None

    if P1 != P2:
        lam = ((y2 - y1) * inverse_mod(x2 - x1, P)) % P
    else:
        if y1 == 0:
            return None
        lam = ((3 * x1 * x1 + A) * inverse_mod(2 * y1, P)) % P

    x3 = (lam * lam - x1 - x2) % P
    y3 = (lam * (x1 - x3) - y1) % P

    return x3, y3


def scalar_mult(k, point):
    result = None
    addend = point

    while k:
        if k & 1:
            result = point_add(result, addend)

        addend = point_add(addend, addend)
        k >>= 1

    return result


def on_curve(point):
    if point is None:
        return True

    x, y = point

    return (
        y * y - (x * x * x + A * x + B)
    ) % P == 0


# =========================
# SHA256 -> integer
# =========================

def hash_int(message):
    return int.from_bytes(
        sha256(message).digest(),
        "big"
    )


# =========================
# Verification
# =========================

print("[+] Checking generator...")
assert on_curve(G)
print("[+] G is on secp256k1")

print("[+] Checking public key...")
assert on_curve(Q)
print("[+] Public key is on curve")

print("[+] Checking generator order...")
assert scalar_mult(N, G) is None
print("[+] N * G = infinity")


# =========================
# ECDSA nonce reuse
#
# s = k^-1 (z + r*d) mod N
#
# Same k:
#
# k = (z1-z2)/(s1-s2) mod N
# =========================

z1 = hash_int(m1)
z2 = hash_int(m2)

print("\n[+] z1 =", hex(z1))
print("[+] z2 =", hex(z2))

if r == r:
    print("[+] Same r detected -> nonce reuse likely")

den = (s1 - s2) % N
num = (z1 - z2) % N

k = (num * inverse_mod(den, N)) % N

print("[+] Recovered k:")
print(hex(k))


# =========================
# Recover private key
#
# d = (s1*k - z1) / r mod N
# =========================

d = ((s1 * k - z1) * inverse_mod(r, N)) % N

print("\n[+] Recovered private key:")
print(hex(d))

print("[+] Private key bytes:")
print(d.to_bytes(32, "big").hex())


# =========================
# Verify recovered private key
# =========================

Q_recovered = scalar_mult(d, G)

print("\n[+] Checking Q = dG ...")

if Q_recovered == Q:
    print("[SUCCESS] Private key verified!")
else:
    print("[FAIL] Private key does NOT match public key")
    print("Calculated Q:")
    print("x =", hex(Q_recovered[0]))
    print("y =", hex(Q_recovered[1]))


# =========================
# Verify both signatures
# =========================

def ecdsa_verify(message, r, s, public_key):

    z = hash_int(message)

    w = inverse_mod(s, N)

    u1 = (z * w) % N
    u2 = (r * w) % N

    X = point_add(
        scalar_mult(u1, G),
        scalar_mult(u2, public_key)
    )

    if X is None:
        return False

    return (X[0] % N) == r


print("\n[+] Signature 1:",
      ecdsa_verify(m1, r, s1, Q))

print("[+] Signature 2:",
      ecdsa_verify(m2, r, s2, Q))


# =========================
# Challenge deterministic nonce
#
# k = SHA256(priv_key_bytes_32BE || message) mod N
# =========================

challenge_message = b"UNLOCK-EXPORT-CSEM-99"

priv_bytes = d.to_bytes(32, "big")

challenge_k = int.from_bytes(
    sha256(priv_bytes + challenge_message).digest(),
    "big"
) % N

print("\n[+] Challenge nonce:")
print(hex(challenge_k))


# =========================
# Summary
# =========================

print("\n" + "=" * 60)
print("RESULT")
print("=" * 60)

print("Private key :", hex(d))
print("Recovered k :", hex(k))
print("Challenge k :", hex(challenge_k))
