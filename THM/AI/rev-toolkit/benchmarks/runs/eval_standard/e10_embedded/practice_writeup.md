# Practice writeup – e10_embedded

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=99a6cca315623383e8e2ddf45631f614e79d2067, for GNU/Linux 3.2.0, not stripped`.

Language indicators: c. Stripped: False.

Strings that stood out:

- `Stage 1 complete. The real check is not here...` at offset 0x2008
- `{KߙhN` at offset 0x3fa4

## Locating the check

- `main` @ 0x1139: is main()
- `register_tm_clones` @ 0x10b0: bit shifts/rotations; (down-weighted: runtime/CRT name)
- `frame_dummy` @ 0x1130: 1 loop(s); (down-weighted: runtime/CRT name)

## Result

- `flag{n3st3d_st4g3_tw0}` – transformation search (xor 0x42), confidence medium, unverified

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. Ghidra headless auto-analysis + decompile main and top-ranked functions – native x86_64 code, 8 functions, top candidates ['main', 'register_tm_clones', 'frame_dummy']
3. carve with size/ratio limits and analyse each extracted file by its real type – 1 embedded file(s): gzip@0x3e50
