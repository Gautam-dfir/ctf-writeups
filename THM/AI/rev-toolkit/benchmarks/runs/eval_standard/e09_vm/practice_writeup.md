# Practice writeup – e09_vm

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=f6116da6df3932bf9ce8be58952597dea8611ebd, for GNU/Linux 3.2.0, not stripped`.

Language indicators: c. Stripped: False.

## Locating the check

- `main` @ 0x1070: reads input: __isoc23_scanf; 1 byte-vs-constant compares (char-by-char check); 8 loop(s); dispatch-loop shape (switch inside loop) - possible VM
- `register_tm_clones` @ 0x1220: bit shifts/rotations; (down-weighted: runtime/CRT name)
- `frame_dummy` @ 0x12a0: 1 loop(s); (down-weighted: runtime/CRT name)

## Result

- `kj{ljej}` – transformation search (xor 0x0f + reverse), confidence low, unverified

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. Ghidra headless auto-analysis + decompile main and top-ranked functions – native x86_64 code, 8 functions, top candidates ['main', 'register_tm_clones', 'frame_dummy']
3. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 2 candidate byte arrays/constants in data sections
4. Z3 bit-vector model (template generated for review) – arithmetic/bitwise-heavy validation (xor_loop)
