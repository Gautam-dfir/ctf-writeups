# Practice writeup – t10_vm

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=e61d4e9917888b2858fcc6c01c0441c23f9c5bca, for GNU/Linux 3.2.0, not stripped`.

Language indicators: c. Stripped: False.

Strings that stood out:

- `Wrong` at offset 0x20a5
- `Correct!` at offset 0x20ab

## Locating the check

- `main` @ 0x1159: references success message; references prompt/password string; reads input: __isoc23_scanf; 1 loop(s)
- `register_tm_clones` @ 0x10d0: bit shifts/rotations; (down-weighted: runtime/CRT name)
- `frame_dummy` @ 0x1150: 1 loop(s); (down-weighted: runtime/CRT name)

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 2 candidate byte arrays/constants in data sections
3. Z3 bit-vector model (template generated for review) – arithmetic/bitwise-heavy validation (xor_loop)
4. angr explore(find=success, avoid=failure) with symbolic stdin – success branch refs ['0x131e'], failure refs ['0x1308', '0x1334']
