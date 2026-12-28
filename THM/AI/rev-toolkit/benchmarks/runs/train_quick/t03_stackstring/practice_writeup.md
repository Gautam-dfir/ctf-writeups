# Practice writeup – t03_stackstring

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=b7faadb118e9ea65faebd637fec5b0613afa8bd4, for GNU/Linux 3.2.0, not stripped`.

Language indicators: c. Stripped: False.

Strings that stood out:

- `Key: ` at offset 0x2004
- `Access granted` at offset 0x200f
- `Access denied` at offset 0x201e

## Locating the check

- `main` @ 0x1169: references success message; references failure message; references prompt/password string; calls compare function(s): memcmp
- `register_tm_clones` @ 0x10e0: bit shifts/rotations; (down-weighted: runtime/CRT name)
- `frame_dummy` @ 0x1160: 1 loop(s); (down-weighted: runtime/CRT name)

## Result

- `flag{st4ck_str1ngs}` – stack string reconstruction (stack-assembly), confidence medium, unverified

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 1 candidate byte arrays/constants in data sections
3. angr explore(find=success, avoid=failure) with symbolic stdin – success branch refs ['0x120c'], failure refs ['0x121d']
