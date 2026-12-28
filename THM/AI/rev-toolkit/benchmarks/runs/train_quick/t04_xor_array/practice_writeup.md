# Practice writeup – t04_xor_array

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=39d7608ebedf0d78dec23dd51ab42c3757095ce7, for GNU/Linux 3.2.0, not stripped`.

Language indicators: c. Stripped: False.

Strings that stood out:

- `!0;26r?flag> ` at offset 0x2020
- `Nope` at offset 0x2033
- `Correct!` at offset 0x2038

## Locating the check

- `main` @ 0x1169: references success message; references flag-like string; reads input: __isoc23_scanf; checks length (strlen)
- `register_tm_clones` @ 0x10e0: bit shifts/rotations; (down-weighted: runtime/CRT name)
- `frame_dummy` @ 0x1160: 1 loop(s); (down-weighted: runtime/CRT name)

## Result

- `flag{x0r_1s_n0t_crypt0}` – transformation search (xor 0x42), confidence medium, unverified
- `oehnrq9{V8zVg9}` – transformation search (xor 0x4b), confidence low, unverified

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 2 candidate byte arrays/constants in data sections
3. Z3 bit-vector model (template generated for review) – arithmetic/bitwise-heavy validation (xor_loop)
4. angr explore(find=success, avoid=failure) with symbolic stdin – success branch refs ['0x121c'], failure refs ['0x11b2', '0x11fa']
