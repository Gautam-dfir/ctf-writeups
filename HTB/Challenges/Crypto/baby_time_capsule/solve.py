#!/usr/bin/env python3

from pwn import remote, context, log
from Crypto.Util.number import long_to_bytes
from functools import reduce
from math import gcd
import gmpy2
import json

HOST =  "154.57.164.67"

PORT =  31281

E = 5
SAMPLES_NEEDED = E


def crt(ciphertexts, moduli):
    """
    Chinese Remainder Theorem.

    Returns x such that:
        x ≡ ciphertexts[i] mod moduli[i]
    """

    product_n = reduce(lambda a, b: a * b, moduli)
    result = 0

    for ciphertext, modulus in zip(ciphertexts, moduli):
        partial_product = product_n // modulus
        inverse = pow(partial_product, -1, modulus)

        result += ciphertext * partial_product * inverse

    return result % product_n


def check_pairwise_coprime(moduli):
    for i in range(len(moduli)):
        for j in range(i + 1, len(moduli)):
            if gcd(moduli[i], moduli[j]) != 1:
                return False

    return True


def collect_capsules(connection, count):
    ciphertexts = []
    moduli = []

    for index in range(count):
        connection.recvuntil(b"(Y/n) ")
        connection.sendline(b"Y")

        response = connection.recvline().decode().strip()
        data = json.loads(response)

        ciphertext = int(data["time_capsule"], 16)
        modulus = int(data["pubkey"][0], 16)
        exponent = int(data["pubkey"][1], 16)

        if exponent != E:
            raise ValueError(
                f"Unexpected exponent: expected {E}, received {exponent}"
            )

        ciphertexts.append(ciphertext)
        moduli.append(modulus)

        log.info(
            f"Collected capsule {index + 1}/{count}: "
            f"n has {modulus.bit_length()} bits"
        )

    return ciphertexts, moduli


def main():
    context.log_level = "info"

    connection = remote(HOST, PORT)

    try:
        ciphertexts, moduli = collect_capsules(
            connection,
            SAMPLES_NEEDED
        )

        if not check_pairwise_coprime(moduli):
            log.warning(
                "Some moduli share a factor. Reconnect and collect fresh samples."
            )
            return

        m_power_e = crt(ciphertexts, moduli)

        message, exact = gmpy2.iroot(m_power_e, E)

        if not exact:
            log.warning(
                "The fifth root was not exact. "
                "Try collecting more capsules and using all of them."
            )
            return

        flag = long_to_bytes(int(message))

        log.success(f"Recovered plaintext: {flag!r}")

        try:
            print(flag.decode())
        except UnicodeDecodeError:
            print(flag)

        connection.recvuntil(b"(Y/n) ")
        connection.sendline(b"N")

    finally:
        connection.close()


if __name__ == "__main__":
    main()
