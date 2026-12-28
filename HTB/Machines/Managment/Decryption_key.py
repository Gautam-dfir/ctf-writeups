#!/usr/bin/env python3
"""
Decrypt assets/app.enc (AES-GCM) using the key embedded in the HTML loader.
Requires: pip install cryptography
"""

import base64
import sys
from pathlib import Path

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KEY_B64 = "C+XDTUB0EuPY7BE+xzRcMP6dNjWd0h0GPxdt8tWSTVY="
ENC_PATH = Path("app.enc")   # change if needed
OUT_PATH = Path("app.js")           # decrypted output

def main() -> None:
    if not ENC_PATH.exists():
        print(f"Error: {ENC_PATH} not found", file=sys.stderr)
        sys.exit(1)

    key = base64.b64decode(KEY_B64)
    raw = base64.b64decode(ENC_PATH.read_text().strip())

    if len(raw) < 13:
        print("Error: ciphertext too short", file=sys.stderr)
        sys.exit(1)

    iv, ciphertext = raw[:12], raw[12:]
    aesgcm = AESGCM(key)

    try:
        plaintext = aesgcm.decrypt(iv, ciphertext, None)
    except Exception as e:
        print(f"Decryption failed: {e}", file=sys.stderr)
        sys.exit(1)

    OUT_PATH.write_bytes(plaintext)
    print(f"Decrypted → {OUT_PATH} ({len(plaintext)} bytes)")

if __name__ == "__main__":
    main()
