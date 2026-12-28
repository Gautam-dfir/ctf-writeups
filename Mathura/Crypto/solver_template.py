#!/usr/bin/env python3
"""
PHANTOM CTF — Solver Template
Fill in the blanks and complete each stage.
"""

import zlib, struct, base64, hashlib
from PIL import Image

# ─── STAGE 1 — Corrupted PNG ────────────────────────────────────────────────
def solve_stage1():
    """
    Objective: Extract the hidden message from classified_image.png
    Tools needed: raw byte manipulation, zlib, XOR
    """
    data = open("classified_image.png", "rb").read()
    
    # TODO: Find the hidden marker in the raw bytes
    # TODO: Extract the compressed blob after the marker
    # TODO: zlib.decompress() it
    # TODO: XOR-decrypt with the right key
    
    print("[Stage 1] Hidden message:", "???")

# ─── STAGE 2 — RSA + AES ────────────────────────────────────────────────────
def solve_stage2():
    """
    Objective: Decrypt stage2_payload.bin
    Tools needed: RsaCtfTool (external), cryptography library
    Steps: Factor RSA pubkey → get private key → decrypt AES key → decrypt payload
    """
    # Step 1: Use RsaCtfTool externally to get the private key PEM
    # python3 RsaCtfTool.py --publickey phantom_pubkey.pem --private
    
    # Step 2: Load recovered private key and decrypt the AES key from encrypted_key.hex
    # priv_key = ...
    # enc_aes_key = bytes.fromhex(...)
    # aes_key = priv_key.decrypt(enc_aes_key, OAEP(...))
    
    # Step 3: Decrypt stage2_payload.bin with AES-128-CBC
    # iv = bytes.fromhex(open("stage2_iv.txt").readlines()[1].strip())
    # ct = open("stage2_payload.bin","rb").read()
    # ...
    
    print("[Stage 2] Decrypted message:", "???")

# ─── STAGE 3 — Multi-layer Encoding ─────────────────────────────────────────
def solve_stage3():
    """
    Objective: Decode transmission_intercept.txt
    Pipeline (in reverse): Base85 → Reverse → XOR 0xFF → Vigenere decrypt
    """
    raw_text = open("transmission_intercept.txt").read()
    # Extract the encoded payload (it's on its own line between the headers)
    encoded = [l for l in raw_text.strip().split("\n") if l and not l.startswith("=") and not l.startswith("C") and not l.startswith("S")][0].strip()
    
    # Step 1: Base85 decode
    decoded = base64.b85decode(encoded)
    
    # Step 2: Reverse bytes
    # TODO
    
    # Step 3: XOR 0xFF (bit-flip)
    # TODO
    
    # Step 4: Vigenere decrypt with key from Stage 1
    # TODO
    
    # Step 5: SHA-256 of the result → XOR key for Stage 5
    # TODO
    
    print("[Stage 3] Plaintext:", "???")
    print("[Stage 3] SHA-256:", "???")

# ─── STAGE 4 — LSB Steganography ────────────────────────────────────────────
def solve_stage4():
    """
    Objective: Extract hidden data from ops_banner.bmp using LSB steganography
    Method: Read LSB of R, G, B channels per pixel → assemble bytes
    """
    img = Image.open("ops_banner.bmp")
    bits = []
    
    # TODO: Iterate over pixels, collect LSBs from R, G, B channels
    # for px in img.getdata():
    #     for channel in px[:3]:
    #         bits.append(channel & 1)
    
    # TODO: Assemble bits into bytes, stop at null byte
    
    print("[Stage 4] Fragment A:", "???")

# ─── STAGE 5 — Custom Binary Format ─────────────────────────────────────────
def solve_stage5():
    """
    Objective: Parse and decode archive.phntm
    Format: Magic(9) + Version(2) + CRC32(4) + Length(4) + XOR_payload(N)
    XOR key: derived from Stage 3 output
    """
    data = open("archive.phntm", "rb").read()
    
    # TODO: Parse magic bytes (first 9 bytes)
    # TODO: Parse version (big-endian uint16)
    # TODO: Parse CRC32 (big-endian uint32)
    # TODO: Parse payload length (big-endian uint32)
    # TODO: Extract payload
    # TODO: Verify CRC32
    # TODO: XOR-decrypt with key from Stage 3
    
    print("[Stage 5] Fragment B:", "???")

if __name__ == "__main__":
    print("=" * 60)
    print("PHANTOM CTF — Solve each stage and recover the flag!")
    print("=" * 60)
    solve_stage1()
    solve_stage2()
    solve_stage3()
    solve_stage4()
    solve_stage5()
    print("\n[FINAL] Combine Fragment A + Fragment B = FLAG")
