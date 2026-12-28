# Practice writeup – e02_repxor

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=d3e1e04f5b67bfef28fed5f74cde7f286513faca, for GNU/Linux 3.2.0, not stripped`.

Language indicators: c. Stripped: False.

Strings that stood out:

- `Enter the secret: ` at offset 0x202b
- `Nope.` at offset 0x2043
- `Yes! That is the flag.` at offset 0x2049

## Locating the check

- `main` @ 0x1169: references failure message; references flag-like string; references prompt/password string; reads input: __isoc23_scanf
- `register_tm_clones` @ 0x10e0: bit shifts/rotations; (down-weighted: runtime/CRT name)
- `frame_dummy` @ 0x1160: 1 loop(s); (down-weighted: runtime/CRT name)

## Result

- `ictf{r3p34t1ng_k3y_x0r}` – transformation search (repeating xor key=deadbeef (b'\xde\xad\xbe\xef') derived from known prefix b'ictf{'), confidence medium, unverified

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. Ghidra headless auto-analysis + decompile main and top-ranked functions – native x86_64 code, 8 functions, top candidates ['main', 'register_tm_clones', 'frame_dummy']
3. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 2 candidate byte arrays/constants in data sections
4. Z3 bit-vector model (template generated for review) – arithmetic/bitwise-heavy validation (xor_loop)
