#!/usr/bin/env python3

import ctypes
import struct

# Load libc
libc = ctypes.CDLL("libc.so.6")

def ror8(v, r):
    r &= 7
    return ((v >> r) | (v << (8 - r))) & 0xff

with open("flag.enc", "rb") as f:
    seed = struct.unpack("<I", f.read(4))[0]
    enc = bytearray(f.read())

print(f"Seed = {seed}")

libc.srand(seed)

plain = bytearray()

for b in enc:
    xor_byte = libc.rand() & 0xff
    rot = libc.rand() & 7

    # undo rotate left -> rotate right
    b = ror8(b, rot)

    # undo xor
    b ^= xor_byte

    plain.append(b)

print(plain.decode(errors="ignore"))

with open("flag.dec", "wb") as f:
    f.write(plain)
