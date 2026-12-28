# Practice writeup – e06_crc_chunks

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=fba678187d9b9e193b0d14b2a96547bab0ce88b1, for GNU/Linux 3.2.0, not stripped`.

Language indicators: c. Stripped: False.

Strings that stood out:

- `/qfvflag: ` at offset 0x2028
- `wrong` at offset 0x2038
- `correct` at offset 0x203e

## Locating the check

- `main` @ 0x11dc: reads input: __isoc23_scanf; checks length (strlen); 1 loop(s); is main()
- `crc32` @ 0x1169: 2 xor operations; 2 loop(s); magic constants: CRC32 polynomial (reflected)
- `register_tm_clones` @ 0x10e0: bit shifts/rotations; (down-weighted: runtime/CRT name)

## Reconstructing the logic

- crc32 chunk brute force: `flag{crc_` 3 chunks of 3 bytes
- crc32 chunk brute force: `flag{crc_chunk_brut3}` 7 chunks of 3 bytes

## Result

- `flag{crc_chunk_brut3}` – CRC32 brute force of 3-byte chunks (crc32 per 3-byte chunk inverted by exhaustive search), confidence medium, verified-by-model
- `flag{crc_` – CRC32 brute force (3-byte chunks) (crc32 inverse), confidence low, verified-by-model

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. Ghidra headless auto-analysis + decompile main and top-ranked functions – native x86_64 code, 9 functions, top candidates ['main', 'crc32', 'register_tm_clones']
3. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets – 3 candidate byte arrays/constants in data sections
4. Z3 bit-vector model (template generated for review) – arithmetic/bitwise-heavy validation (xor_loop)
5. angr explore(find=success, avoid=failure) with symbolic stdin – success branch refs ['0x12c2'], failure refs ['0x122a', '0x128a']
