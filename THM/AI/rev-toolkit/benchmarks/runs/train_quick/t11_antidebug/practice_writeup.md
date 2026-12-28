# Practice writeup – t11_antidebug

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=e2e79bc693ff2392281561782736ffa6123e3589, for GNU/Linux 3.2.0, not stripped`.

Language indicators: c. Stripped: False.

Strings that stood out:

- `ptrace` at offset 0x4dc
- `1i#'flag: ` at offset 0x2020
- `Correct!` at offset 0x2033
- `t11_antidebug.c` at offset 0x34d7

## Locating the check

- `main` @ 0x1179: references success message; references flag-like string; reads input: __isoc23_scanf; checks length (strlen)
- `register_tm_clones` @ 0x10f0: bit shifts/rotations; (down-weighted: runtime/CRT name)
- `frame_dummy` @ 0x1170: 1 loop(s); (down-weighted: runtime/CRT name)

## Result

- `flag{4nt1_d3bug_k3y}` – transformation search (xor 0x5a), confidence medium, unverified

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 2 candidate byte arrays/constants in data sections
3. Z3 bit-vector model (template generated for review) – arithmetic/bitwise-heavy validation (xor_loop)
4. angr explore(find=success, avoid=failure) with symbolic stdin – success branch refs ['0x1258'], failure refs []
