# Practice writeup – t02_charcheck_stripped

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=d169c18fa772d2a0780e40eb2b0c71a13ce5b6db, for GNU/Linux 3.2.0, stripped`.

Language indicators: c. Stripped: True.

Strings that stood out:

- `Enter flag: ` at offset 0x2004
- `Correct!` at offset 0x2016
- `Wrong!` at offset 0x201f

## Locating the check

- `main` @ 0x1344: references success message; references failure message; references flag-like string; references prompt/password string
- `sub_1169` @ 0x1169: checks length (strlen); 18 byte-vs-constant compares (char-by-char check)
- `sub_10b0` @ 0x10b0: bit shifts/rotations; 1 loop(s); dispatch-loop shape (switch inside loop) - possible VM

## Reconstructing the logic

- char-by-char comparison: `flag{ch4r_by_ch4r}` 

## Result

- `flag{ch4r_by_ch4r}` – char-by-char compare reconstruction (capstone) (identity), confidence medium, unverified

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. function discovery via entry point/__libc_start_main + call targets, rank by string xrefs and compare/input imports – no .symtab (stripped)
3. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 1 candidate byte arrays/constants in data sections
4. angr explore(find=success, avoid=failure) with symbolic stdin – success branch refs ['0x138b'], failure refs ['0x1394']
