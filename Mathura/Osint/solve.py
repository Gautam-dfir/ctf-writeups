
#!/usr/bin/env python3
"""
PROJECT GAUNTLET — coordinate-derived AES-256-CBC solver

Usage:
    python3 solve_gauntlet.py PROJECT_GAUNTLET_dist.zip

Enter verified coordinates to four decimal places.
The solver does not brute-force the key.
"""

import sys
import zipfile
import hashlib
import re
from decimal import Decimal
from pathlib import Path

from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

IV = b"SAN_VALERIO_2026"

# Stage order confirmed by fleet tags and recovered evidence.
STAGES = [
    ("Stage 01", "F", "VX-74-01", "VAL"),
    ("Stage 02", "A", "VX-74-02", "ER"),
    ("Stage 03", "C", "VX-74-03", "IO"),
]

BASE = "dist/PROJECT_GAUNTLET/"


def read_evidence(archive):
    """Display the supporting evidence supplied in the ZIP."""
    files = [
        BASE + "README.txt",
        BASE + "intercepted/dispatch_log.txt",
        BASE + "intercepted/garage_specs.txt",
        BASE + "recovered/notes_5077.txt",
        BASE + "recovered/receipt_3381.txt",
    ]

    for filename in files:
        print(f"\n{'=' * 18} {filename} {'=' * 18}")
        try:
            print(archive.read(filename).decode("utf-8"))
        except KeyError:
            print("File not found in archive.")


def get_coordinate(label):
    """Accept a verified signed decimal coordinate with 4 decimals."""
    while True:
        value = input(f"{label} (4 decimal places): ").strip()

        if not re.fullmatch(r"-?\d+\.\d{4}", value):
            print("Enter a coordinate such as 34.0522 or -118.2437.")
            continue

        number = Decimal(value)

        if not Decimal("-180") <= number <= Decimal("180"):
            print("Coordinate is outside the valid range.")
            continue

        return value


def fraction_digits(coordinate):
    """Return the four digits after the decimal point, preserving zeros."""
    return coordinate.split(".")[1]


def main():
    if len(sys.argv) != 2:
        print(f"Usage: python3 {Path(sys.argv[0]).name} "
              "<PROJECT_GAUNTLET_dist.zip>")
        sys.exit(1)

    archive_path = Path(sys.argv[1])

    if not archive_path.is_file():
        sys.exit(f"ZIP not found: {archive_path}")

    with zipfile.ZipFile(archive_path, "r") as archive:
        print("\n[*] Reading challenge evidence...")
        read_evidence(archive)

        # Enter coordinates in chronological stage order.
        canonical_parts = []
        tokens = []

        print("\n[*] Coordinate collection")
        print("Use verified real-world coordinates, not guesses.\n")

        for stage, site, vehicle, token in STAGES:
            print(f"\n{stage}: Site {site} — {vehicle}")

            lat = get_coordinate("Latitude")
            lon = get_coordinate("Longitude")

            # Validate geographic ranges independently.
            if not Decimal("-90") <= Decimal(lat) <= Decimal("90"):
                sys.exit("Invalid latitude range.")
            if not Decimal("-180") <= Decimal(lon) <= Decimal("180"):
                sys.exit("Invalid longitude range.")

            canonical_parts.extend([
                fraction_digits(lat),
                fraction_digits(lon),
            ])
            tokens.append(token)

        checkpoint = "".join(tokens)
        canonical = "".join(canonical_parts)

        print("\n[*] Checkpoint:", checkpoint)
        print("[*] Canonical coordinate string:", canonical)
        print("[*] Canonical length:", len(canonical))

        if checkpoint != "VALERIO":
            sys.exit("Checkpoint mismatch; check stage order.")
        if len(canonical) != 24 or not canonical.isdigit():
            sys.exit("Invalid canonical coordinate string.")

        # SHA-256 produces the required 32-byte AES-256 key.
        key = hashlib.sha256(canonical.encode("ascii")).digest()

        print("[*] Derived AES key (hex):", key.hex())

        encrypted_path = BASE + "final/FINAL_RUN.enc"
        ciphertext = archive.read(encrypted_path)

        if len(ciphertext) == 0 or len(ciphertext) % AES.block_size:
            sys.exit("Ciphertext length is invalid for AES-CBC.")

        cipher = AES.new(key, AES.MODE_CBC, IV)
        plaintext_padded = cipher.decrypt(ciphertext)

        try:
            plaintext = unpad(plaintext_padded, AES.block_size)
        except ValueError:
            sys.exit(
                "\nDecryption failed: invalid PKCS#7 padding.\n"
                "Check the exact coordinates, four-digit precision, "
                "and chronological stage order."
            )

        try:
            result = plaintext.decode("utf-8")
        except UnicodeDecodeError:
            sys.exit("Decryption produced non-UTF-8 plaintext.")

        print("\n" + "=" * 45)
        print("DECRYPTED PLAINTEXT:")
        print(result)
        print("=" * 45)

        match = re.search(r"FLAG\{[^}\r\n]+\}", result)
        if match:
            print("\nSUCCESS! Flag:", match.group(0))
        else:
            print("\nPlaintext recovered, but no standard FLAG{...} "
                  "pattern was found.")


if __name__ == "__main__":
    main()
