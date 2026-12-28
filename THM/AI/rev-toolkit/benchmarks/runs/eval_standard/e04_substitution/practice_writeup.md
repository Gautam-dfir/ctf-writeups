# Practice writeup – e04_substitution

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=8114c957e893695284d70b383ca6cb22c8ea6cbe, for GNU/Linux 3.2.0, not stripped`.

Language indicators: c. Stripped: False.

Strings that stood out:

- `AFlag please: ` at offset 0x2137
- `Wrong!` at offset 0x214b
- `Correct!` at offset 0x2152

## Locating the check

- `main` @ 0x1169: references success message; references failure message; reads input: __isoc23_scanf; checks length (strlen)
- `register_tm_clones` @ 0x10e0: bit shifts/rotations; (down-weighted: runtime/CRT name)
- `frame_dummy` @ 0x1160: 1 loop(s); (down-weighted: runtime/CRT name)

## Result

- `DSCI{s_b0x_subst1tut10n}` – transformation search (inverse 256-byte substitution table), confidence high, format-match

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. Ghidra headless auto-analysis + decompile main and top-ranked functions – native x86_64 code, 8 functions, top candidates ['main', 'register_tm_clones', 'frame_dummy']
3. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 2 candidate byte arrays/constants in data sections
4. angr explore(find=success, avoid=failure) with symbolic stdin – success branch refs ['0x1227'], failure refs ['0x11b2', '0x1205']
