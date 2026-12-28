#!/usr/bin/env python3
"""Recover the Pocketflag PIN and flag from the ELF, without running the decoder.

Usage: python3 solve_pocketflag.py inputs/pocketflag [--native]
"""
import struct
import subprocess
import sys
from pathlib import Path

LOADER = "/lib64/ld-linux-x86-64.so.2"
PT_LOAD = 1
TRAP_VA = 0x401957
TRAP_LEN = 9
BUFFER_VA = 0x404040
BUFFER_LEN = 26


def read_va(data, va, length):
    """Return `length` bytes at virtual address `va` from the PT_LOAD segments."""
    phoff, = struct.unpack_from("<Q", data, 0x20)
    phentsize, phnum = struct.unpack_from("<HH", data, 0x36)
    for i in range(phnum):
        p_type, _flags, p_offset, p_vaddr, _paddr, p_filesz = struct.unpack_from(
            "<IIQQQQ", data, phoff + i * phentsize)
        if p_type == PT_LOAD and p_vaddr <= va and va + length <= p_vaddr + p_filesz:
            start = p_offset + (va - p_vaddr)
            return data[start:start + length]
    raise ValueError(f"no PT_LOAD segment holds {va:#x}")


def solve_pin():
    # Comparisons at 0x4017bf, 0x401806, 0x40184d, 0x40187e, with ASCII bytes a, b, c, d:
    #   a + d == 0x68,  b ^ c == 3,  a ^ b == 1,  c == 0x34
    c = 0x34
    b = c ^ 3
    a = b ^ 1
    d = 0x68 - a
    return bytes([a, b, c, d]).decode()


def pin_checks(pin):
    a, b, c, d = pin.encode()
    return [a + d == 0x68, (b ^ c) == 3, (a ^ b) == 1, c == 0x34]


def derive_keys(pin):
    a, b, c, d = pin.encode()
    k1 = ((a ^ 0x15) + (b ^ 0x2A)) & 0xFF
    k2 = ((c ^ 0x4C) - (d ^ 0x11)) & 0xFF
    return k1, k2


def decode(encrypted, pin):
    k1, k2 = derive_keys(pin)
    # Combined form of the SIGTRAP handler's XOR and subtract steps.
    return bytes(((byte ^ ((k1 + 0x17 + i) & 0xFF)) - (k2 ^ 0x05)) & 0xFF
                 for i, byte in enumerate(encrypted))


def main():
    path = Path(sys.argv[1])
    data = path.read_bytes()
    pin = solve_pin()
    checks = pin_checks(pin)
    k1, k2 = derive_keys(pin)
    encrypted = read_va(data, BUFFER_VA, BUFFER_LEN)
    plain = decode(encrypted, pin).decode()
    trap = read_va(data, TRAP_VA, TRAP_LEN)

    print(f"PIN: {pin}")
    print(f"ASCII values: {[ord(ch) for ch in pin]}")
    print(f"Checks satisfied: {all(checks)} {checks}")
    print(f"K1=0x{k1:02x}  K2=0x{k2:02x}")
    print(f"Trap program at {TRAP_VA:#x}: {trap.hex(' ')}")
    print(f"Encrypted buffer at {BUFFER_VA:#x}: {encrypted.hex(' ')}")
    print(f"Static decode: {plain}")

    if "--native" in sys.argv:
        run = subprocess.run([LOADER, str(path), pin], capture_output=True, text=True, timeout=10)
        native = run.stdout.strip()
        print(f"Native output: {native}")
        print(f"Native matches static decode: {native == plain}")


if __name__ == "__main__":
    main()
