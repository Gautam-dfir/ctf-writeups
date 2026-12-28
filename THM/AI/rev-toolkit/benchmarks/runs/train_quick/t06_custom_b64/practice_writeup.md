# Practice writeup – t06_custom_b64

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=14f9c503f0c84040f9dfaff2d509fe07e13b4b6d, for GNU/Linux 3.2.0, not stripped`.

Language indicators: c. Stripped: False.

Strings that stood out:

- `Flag: ` at offset 0x20a5
- `Correct!` at offset 0x20b2
- `Wrong!` at offset 0x20bb

## Locating the check

- `main` @ 0x1457: references success message; references failure message; references flag-like string; calls compare function(s): strcmp
- `enc` @ 0x1179: bit shifts/rotations; 1 loop(s)
- `register_tm_clones` @ 0x10f0: bit shifts/rotations; (down-weighted: runtime/CRT name)

## Result

- `flag{cust0m_b64_alph4b3t}` – custom base64 alphabet decode (custom b64 alphabet ZYXWVUTSRQPONMLK...), confidence medium, unverified

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 3 candidate byte arrays/constants in data sections
3. Z3 bit-vector model (template generated for review) – arithmetic/bitwise-heavy validation (shift_rot)
4. angr explore(find=success, avoid=failure) with symbolic stdin – success branch refs ['0x14d3'], failure refs ['0x14dc']
