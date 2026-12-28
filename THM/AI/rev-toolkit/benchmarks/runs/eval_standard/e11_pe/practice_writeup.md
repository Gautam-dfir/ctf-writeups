# Practice writeup – e11_pe.exe

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `PE32+ executable for MS Windows 5.02 (console), x86-64, 18 sections`.

Language indicators: c/c++ (mingw-gcc). Stripped: True.

Strings that stood out:

- `Serial: ` at offset 0x10c14
- `Bad serial` at offset 0x10c22
- `Good serial` at offset 0x10c2d
- `Mingw-w64 runtime failure:` at offset 0x10de0
- `  VirtualQuery failed for %d bytes at address %p` at offset 0x10e20
- `  VirtualProtect failed with code 0x%x` at offset 0x10e58
- `EnterCriticalSection` at offset 0x1345a
- `<GNU C23 15-win32 -m64 -masm=att -mtune=generic -march=x86-64 -g -O2 -fno-builti` at offset 0x1480c

## Locating the check

- `sub_14000d020` @ 0x14000d020: 7 byte-vs-constant compares (char-by-char check); 6 xor operations; bit shifts/rotations; 150 loop(s)
- `sub_140002c50` @ 0x140002c50: 10 byte-vs-constant compares (char-by-char check); 3 xor operations; bit shifts/rotations; 407 loop(s)
- `sub_14000f3c0` @ 0x14000f3c0: 5 byte-vs-constant compares (char-by-char check); 2 xor operations; bit shifts/rotations; 92 loop(s)

## Result

- `flag{w1nd0ws_p3_add}` – transformation search (sub 0x31 (encoded with add 0x31)), confidence medium, unverified

## Steps to reproduce

1. activate pe_analysis – PE header (MZ/PE\0\0)
2. function discovery via entry point/__libc_start_main + call targets, rank by string xrefs and compare/input imports – no .symtab (stripped)
3. Ghidra headless auto-analysis + decompile main and top-ranked functions – native x86_64 code, 133 functions, top candidates ['sub_14000d020', 'sub_140002c50', 'sub_14000f3c0']
4. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 81 candidate byte arrays/constants in data sections
5. Z3 bit-vector model (template generated for review) – arithmetic/bitwise-heavy validation (arith_heavy, xor_loop, shift_rot)
