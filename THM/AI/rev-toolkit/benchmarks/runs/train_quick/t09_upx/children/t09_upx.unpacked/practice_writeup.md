# Practice writeup – t09_upx.unpacked

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB executable, x86-64, version 1 (GNU/Linux), statically linked, BuildID[sha1]=ffcf62a312f8a029de3a5377b50261b4dfd01d97, for GNU/Linux 3.2.0, not stripped`.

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

- `main` @ 0x4017e5: references success message; references flag-like string; checks length (strlen); 1 loop(s)
- `_dl_map_object_from_fd.constprop.0` @ 0x4758e0: references failure message; calls compare function(s): strcmp; checks length (strlen); 2 byte-vs-constant compares (char-by-char check)
- `printf_positional` @ 0x404fa0: references failure message; checks length (strlen); 4 byte-vs-constant compares (char-by-char check); bit shifts/rotations

## Result

- `flag{p4ck3d_w1th_upx}` – transformation search (xor 0x42), confidence medium, unverified
- `lactf{ `{y/zhhf"fdve/pl}` – transformation search (repeating xor key=0f000d1a09 (b'\x0f\x00\r\x1a\t') derived from known prefix b'lactf{'), confidence low, unverified

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 774 candidate byte arrays/constants in data sections
3. Z3 bit-vector model (template generated for review) – arithmetic/bitwise-heavy validation (xor_loop, shift_rot)
4. angr explore(find=success, avoid=failure) with symbolic argv[1] – success branch refs ['0x401898', '0x41c210'], failure refs ['0x40182e', '0x401876', '0x40431d']
