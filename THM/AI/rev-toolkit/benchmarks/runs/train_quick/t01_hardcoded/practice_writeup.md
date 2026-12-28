# Practice writeup – t01_hardcoded

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=a100dc00a351a1432cbf9bbfcec837b477597e1f, for GNU/Linux 3.2.0, not stripped`.

Language indicators: c. Stripped: False.

Strings that stood out:

- `Password: ` at offset 0x2008
- `flag{h4rdc0ded_str1ngs_ar3_e4sy}` at offset 0x2018
- `Correct! Well done.` at offset 0x2039
- `Wrong password.` at offset 0x204d

## Locating the check

- `main` @ 0x1179: references success message; references failure message; references flag-like string; references prompt/password string
- `register_tm_clones` @ 0x10f0: bit shifts/rotations; (down-weighted: runtime/CRT name)
- `frame_dummy` @ 0x1170: 1 loop(s); (down-weighted: runtime/CRT name)

## Result

- `flag{h4rdc0ded_str1ngs_ar3_e4sy}` – transformation search (repeating xor key=0000 (b'\x00\x00') derived from known prefix b'flag{'), confidence high, unverified

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 2 candidate byte arrays/constants in data sections
3. angr explore(find=success, avoid=failure) with symbolic stdin – success branch refs ['0x11ee'], failure refs ['0x11ff']
