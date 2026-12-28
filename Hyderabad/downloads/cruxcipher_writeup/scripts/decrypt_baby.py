#!/usr/bin/env python3
"""Recover the Vigenere key from a known prefix and decrypt the transcribed flag.

Usage: python3 decrypt_baby.py 'jvuAiroiy{xh1v_1m4il_q1nl7_h4y3_4_c0pjyzw1oq}'
"""
import sys

KNOWN_PREFIX = "cruXipher"


def shift_letter(ch, k, sign):
    base = ord("a") if ch.islower() else ord("A")
    return chr((ord(ch) - base + sign * k) % 26 + base)


def key_fragment(ciphertext, prefix):
    """Key letters implied by the prefix; only alphabetic characters consume key."""
    frag = []
    for c, p in zip((ch for ch in ciphertext if ch.isalpha()), (ch for ch in prefix if ch.isalpha())):
        frag.append((ord(c.lower()) - ord(p.lower())) % 26)
    return frag


def shortest_period(frag):
    for period in range(1, len(frag) + 1):
        if all(frag[i] == frag[i % period] for i in range(len(frag))):
            return frag[:period]
    return frag


def apply_key(text, key, sign):
    out = []
    idx = 0
    for ch in text:
        if ch.isalpha():
            out.append(shift_letter(ch, key[idx % len(key)], sign))
            idx += 1
        else:
            out.append(ch)
    return "".join(out)


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__.strip())
    ciphertext = sys.argv[1]

    frag = key_fragment(ciphertext, KNOWN_PREFIX)
    key = shortest_period(frag)
    key_text = "".join(chr(ord("a") + k) for k in key)
    frag_text = "".join(chr(ord("a") + k) for k in frag)
    plaintext = apply_key(ciphertext, key, -1)
    reencrypted = apply_key(plaintext, key, +1)

    print(f"Ciphertext: {ciphertext}")
    print(f"Known prefix: {KNOWN_PREFIX}")
    print(f"Recovered key fragment: {frag_text}")
    print(f"Shortest consistent repeating key: {key_text}")
    print(f"Plaintext: {plaintext}")
    print(f"Re-encryption matches ciphertext: {reencrypted == ciphertext}")


if __name__ == "__main__":
    main()
