# Practice writeup – e03_idx

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=1ffa10103fc6d692f3e738ac61bdc402cf2577f9, for GNU/Linux 3.2.0, not stripped`.

Language indicators: c. Stripped: False.

Strings that stood out:

- `YLDpassword? ` at offset 0x2027
- `denied` at offset 0x203a
- `granted` at offset 0x2041

## Locating the check

- `main` @ 0x1169: reads input: __isoc23_scanf; checks length (strlen); 1 loop(s); is main()
- `register_tm_clones` @ 0x10e0: bit shifts/rotations; (down-weighted: runtime/CRT name)
- `frame_dummy` @ 0x1160: 1 loop(s); (down-weighted: runtime/CRT name)

## Result

- `CUSTOM{p0s1t10n_d3p3nd3nt}` – transformation search (xor index (i*1+0x20)), confidence high, format-match

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. Ghidra headless auto-analysis + decompile main and top-ranked functions – native x86_64 code, 8 functions, top candidates ['main', 'register_tm_clones', 'frame_dummy']
3. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 2 candidate byte arrays/constants in data sections
4. Z3 bit-vector model (template generated for review) – arithmetic/bitwise-heavy validation (xor_loop)
