#!/usr/bin/env python3

from pathlib import Path


KNOWN_MESSAGE = (
    b"Our counter agencies have intercepted your messages and a lot "
    b"of your agent's identities have been exposed. In a matter of "
    b"days all of them will be captured"
)


def xor_bytes(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))


def main() -> None:
    lines = Path("out.txt").read_text().strip().splitlines()

    if len(lines) != 3:
        raise ValueError("out.txt must contain nonce, encrypted message and encrypted flag")

    nonce = bytes.fromhex(lines[0])
    encrypted_message = bytes.fromhex(lines[1])
    encrypted_flag = bytes.fromhex(lines[2])

    if len(encrypted_message) < len(KNOWN_MESSAGE):
        raise ValueError("Encrypted message is shorter than the known plaintext")

    # C1 = P1 XOR keystream
    # Therefore keystream = C1 XOR P1
    keystream = xor_bytes(
        encrypted_message[:len(KNOWN_MESSAGE)],
        KNOWN_MESSAGE
    )

    if len(encrypted_flag) > len(keystream):
        raise ValueError(
            "Flag is longer than the recovered keystream. "
            "Only the first known-message-length bytes can be recovered."
        )

    # C2 = FLAG XOR same_keystream
    recovered_flag = xor_bytes(
        encrypted_flag,
        keystream[:len(encrypted_flag)]
    )

    print(f"[+] Nonce: {nonce.hex()}")
    print(f"[+] Recovered flag bytes: {recovered_flag!r}")

    try:
        print(f"[+] Flag: {recovered_flag.decode()}")
    except UnicodeDecodeError:
        print("[!] Flag is not valid UTF-8")


if __name__ == "__main__":
    main()
