# Practice writeup – t05_arith

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=a917da9fd333cc338332fa75908dc8ac477762af, for GNU/Linux 3.2.0, not stripped`.

Language indicators: c. Stripped: False.

Strings that stood out:

- `[[$Input: ` at offset 0x2021
- `Invalid` at offset 0x2031
- `Success!` at offset 0x2039

## Locating the check

- `main` @ 0x119a: references success message; references prompt/password string; reads input: __isoc23_scanf; checks length (strlen)
- `rol8` @ 0x1169: bit shifts/rotations
- `register_tm_clones` @ 0x10e0: bit shifts/rotations; (down-weighted: runtime/CRT name)

## Result

- `flag{r0t4t3_4nd_4dd}` – transformation search (ror 3 → sub 0x07), confidence medium, unverified

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 2 candidate byte arrays/constants in data sections
3. angr explore(find=success, avoid=failure) with symbolic stdin – success branch refs ['0x125a'], failure refs ['0x11e3', '0x1238']
