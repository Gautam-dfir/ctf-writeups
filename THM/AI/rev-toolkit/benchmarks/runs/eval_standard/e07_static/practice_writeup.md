# Practice writeup – e07_static

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB executable, x86-64, version 1 (GNU/Linux), statically linked, BuildID[sha1]=09beff1984fbaed4b35aeeb0e89dcc4431573387, for GNU/Linux 3.2.0, not stripped`.

Language indicators: c. Stripped: False.

Strings that stood out:

- `{(H9` at offset 0x1366f
- `=y{	` at offset 0x310b2
- `=a{	` at offset 0x310ca
- `=N{	` at offset 0x310dd
- `.t{H` at offset 0x524f2
- `{8H)` at offset 0x56889
- `<lt{<ztw<s` at offset 0x7a411
- `{	zt` at offset 0x907c8

## Locating the check

- `main` @ 0x4017e5: references success message; references failure message; references prompt/password string; checks length (strlen)
- `__vfscanf_internal` @ 0x409870: calls compare function(s): strcmp; checks length (strlen); 25 byte-vs-constant compares (char-by-char check); 3 xor operations
- `_dl_map_object_from_fd.constprop.0` @ 0x4758e0: references failure message; calls compare function(s): strcmp; checks length (strlen); 2 byte-vs-constant compares (char-by-char check)

## Result

- `flag{st4t1c_l1nk3d_x0r}` – transformation search (xor 0x6b), confidence medium, unverified
- `lactf{ `{y/zhhf"fdve/pl}` – transformation search (repeating xor key=0f000d1a09 (b'\x0f\x00\r\x1a\t') derived from known prefix b'lactf{'), confidence low, unverified

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. Ghidra headless auto-analysis + decompile main and top-ranked functions – native x86_64 code, 1158 functions, top candidates ['main', '__vfscanf_internal', '_dl_map_object_from_fd.constprop.0']
3. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 774 candidate byte arrays/constants in data sections
4. Z3 bit-vector model (template generated for review) – arithmetic/bitwise-heavy validation (xor_loop, shift_rot)
5. angr explore(find=success, avoid=failure) with symbolic argv[1] – success branch refs ['0x4018a7', '0x41c210'], failure refs ['0x40183d', '0x401885', '0x40432d']
