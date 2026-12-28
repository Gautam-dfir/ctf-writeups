# Practice writeup – t08_prng

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=8a8b56692cb16499442df4d88d33da952e9fefaf, for GNU/Linux 3.2.0, not stripped`.

Language indicators: c. Stripped: False.

Strings that stood out:

- `Fail` at offset 0x202f
- `Correct!` at offset 0x2034

## Locating the check

- `main` @ 0x1189: references success message; reads input: __isoc23_scanf; checks length (strlen); 1 loop(s)
- `register_tm_clones` @ 0x1100: bit shifts/rotations; (down-weighted: runtime/CRT name)
- `frame_dummy` @ 0x1180: 1 loop(s); (down-weighted: runtime/CRT name)

## Result

- `flag{s33d3d_r4nd0m}` – transformation search (xor with glibc rand()&0xff, srand(1337), skipped 0), confidence medium, unverified

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 2 candidate byte arrays/constants in data sections
3. Z3 bit-vector model (template generated for review) – arithmetic/bitwise-heavy validation (xor_loop)
4. angr explore(find=success, avoid=failure) with symbolic stdin – success branch refs ['0x1254'], failure refs ['0x11dd', '0x1232']
