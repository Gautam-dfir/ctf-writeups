# Practice writeup – t02_charcheck

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=85c31915e362d1bdced01246253fd20a0d1801e3, for GNU/Linux 3.2.0, not stripped`.

Language indicators: c. Stripped: False.

Strings that stood out:

- `Enter flag: ` at offset 0x2004
- `Correct!` at offset 0x2016
- `Wrong!` at offset 0x201f
- `t02_charcheck.c` at offset 0x34b7
- `check` at offset 0x35ec

## Locating the check

- `main` @ 0x1344: references success message; references failure message; references flag-like string; references prompt/password string
- `check` @ 0x1169: checks length (strlen); 18 byte-vs-constant compares (char-by-char check)
- `register_tm_clones` @ 0x10e0: bit shifts/rotations; (down-weighted: runtime/CRT name)

## Reconstructing the logic

- char-by-char comparison: `flag{ch4r_by_ch4r}` 

## Result

- `flag{ch4r_by_ch4r}` – char-by-char compare reconstruction (capstone) (identity), confidence medium, unverified

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 1 candidate byte arrays/constants in data sections
3. angr explore(find=success, avoid=failure) with symbolic stdin – success branch refs ['0x138b'], failure refs ['0x1394']
