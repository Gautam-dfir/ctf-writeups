# Practice writeup – t07_linear

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=e9a9d58a9ec87404841cc4dc922466835e62f67a, for GNU/Linux 3.2.0, not stripped`.

Language indicators: c. Stripped: False.

Strings that stood out:

- `Enter key: ` at offset 0x2004
- `Wrong length` at offset 0x2015
- `Correct!` at offset 0x2022
- `Wrong!` at offset 0x202b

## Locating the check

- `main` @ 0x1169: references success message; references failure message; references prompt/password string; reads input: __isoc23_scanf
- `register_tm_clones` @ 0x10e0: bit shifts/rotations; (down-weighted: runtime/CRT name)
- `frame_dummy` @ 0x1160: 1 loop(s); (down-weighted: runtime/CRT name)

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 2 candidate byte arrays/constants in data sections
3. Z3 bit-vector model (template generated for review) – arithmetic/bitwise-heavy validation (arith_heavy, shift_rot)
4. angr explore(find=success, avoid=failure) with symbolic stdin – success branch refs ['0x1309'], failure refs ['0x11b2', '0x131a']
