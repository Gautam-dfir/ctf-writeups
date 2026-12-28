# Practice writeup – t14_go

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB executable, x86-64, version 1 (SYSV), statically linked, Go BuildID=m0GKe1HLpgEN-jBYprxP/pDbtfOZyJWfTtxs2AFS_/VtPGwgmhBruXYNXi7Mjg/oE1pohac6ICztqnn6UGE, BuildID[sha1]=e2b7358db3d7da835ba33361921ad0f27d35a6d7, stripped`.

Language indicators: go. Stripped: True.

Strings that stood out:

- `debugCal` at offset 0x159b5
- `debugCal` at offset 0x15a14
- `debugCalH9` at offset 0x15a7a
- `debugCalH9` at offset 0x15ad0
- `debugCalH9` at offset 0x15b12
- `D${1` at offset 0x1664b
- `v{UH` at offset 0x1d6e4
- `v{UH` at offset 0x311c4

## Locating the check

- `main.main` @ 0x4a0200: references success message; references failure message; references flag-like string; 4 loop(s)
- `internal/bisect.New` @ 0x490fc0: 8 byte-vs-constant compares (char-by-char check); 2 xor operations; bit shifts/rotations; 8 loop(s)
- `internal/strconv.AppendComplex` @ 0x403e00: references failure message; 1 byte-vs-constant compares (char-by-char check); bit shifts/rotations; 1 loop(s)

## Result

- `flag{g0_r3v3rs1ng}` – transformation search (xor 0x21), confidence medium, unverified

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. parse pclntab to recover function names, focus on main.* package – Go build info / .gopclntab present
3. function discovery via entry point/__libc_start_main + call targets, rank by string xrefs and compare/input imports – no .symtab (stripped)
4. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 773 candidate byte arrays/constants in data sections
5. Z3 bit-vector model (template generated for review) – arithmetic/bitwise-heavy validation (xor_loop, shift_rot)
