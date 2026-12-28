# Practice writeup – e05_multilayer

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=8c7bf46cb0c4d1f264003918e9b8d1e59ad9fdf1, for GNU/Linux 3.2.0, not stripped`.

Language indicators: c. Stripped: False.

Strings that stood out:

- `Input: ` at offset 0x2025
- `Fail` at offset 0x2032
- `Success` at offset 0x2037

## Locating the check

- `main` @ 0x1169: references prompt/password string; reads input: __isoc23_scanf; checks length (strlen); 1 loop(s)
- `register_tm_clones` @ 0x10e0: bit shifts/rotations; (down-weighted: runtime/CRT name)
- `frame_dummy` @ 0x1160: 1 loop(s); (down-weighted: runtime/CRT name)

## Result

- `CTF7{l4y3r3d_r3v3rs3}` – transformation search (xor 0x5c + reverse), confidence medium, unverified

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. Ghidra headless auto-analysis + decompile main and top-ranked functions – native x86_64 code, 8 functions, top candidates ['main', 'register_tm_clones', 'frame_dummy']
3. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 2 candidate byte arrays/constants in data sections
4. Z3 bit-vector model (template generated for review) – arithmetic/bitwise-heavy validation (xor_loop)
5. angr explore(find=success, avoid=failure) with symbolic stdin – success branch refs ['0x1227'], failure refs ['0x11b7', '0x1202']
