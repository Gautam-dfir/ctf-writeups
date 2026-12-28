# Practice writeup – e01_charcheck_xor

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=b75cf05480032edc1539523c205a9a7802e145a0, for GNU/Linux 3.2.0, stripped`.

Language indicators: c. Stripped: True.

Strings that stood out:

- `Congratulations` at offset 0x200c
- `Incorrect` at offset 0x201c

## Locating the check

- `sub_1169` @ 0x1169: checks length (strlen); 14 byte-vs-constant compares (char-by-char check)
- `main` @ 0x12e0: reads input: __isoc23_scanf; is main()
- `sub_10b0` @ 0x10b0: bit shifts/rotations; 1 loop(s); dispatch-loop shape (switch inside loop) - possible VM

## Reconstructing the logic

- char-by-char comparison: `CTF{x0r_chks!}` 

## Result

- `CTF{x0r_chks!}` – char-by-char compare reconstruction (capstone) (identity), confidence medium, unverified

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. function discovery via entry point/__libc_start_main + call targets, rank by string xrefs and compare/input imports – no .symtab (stripped)
3. Ghidra headless auto-analysis + decompile main and top-ranked functions – native x86_64 code, 4 functions, top candidates ['sub_1169', 'main', 'sub_10b0']
4. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 1 candidate byte arrays/constants in data sections
5. angr explore(find=success, avoid=failure) with symbolic stdin – success branch refs ['0x1327'], failure refs ['0x1330']
