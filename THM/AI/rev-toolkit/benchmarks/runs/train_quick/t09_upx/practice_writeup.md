# Practice writeup – t09_upx

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB executable, x86-64, version 1 (GNU/Linux), statically linked, no section header`.

Language indicators: c. Stripped: True.

Strings that stood out:

- `A{AwP` at offset 0x7b3
- `?{?j` at offset 0x95b
- `P.#{]m` at offset 0x9e4
- `{2x+` at offset 0x13c7
- `={S7` at offset 0x1962
- ``K{v` at offset 0x1e65
- `{LËL` at offset 0x245f
- `{[~L` at offset 0x2cb4

## Result

- `flag{p4ck3d_w1th_upx}` – transformation search (xor 0x42), confidence medium, unverified
- `lactf{ `{y/zhhf"fdve/pl}` – transformation search (repeating xor key=0f000d1a09 (b'\x0f\x00\r\x1a\t') derived from known prefix b'lactf{'), confidence low, unverified

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. upx -d on a working copy (repair tampered magic if needed), then analyse the result – UPX signatures: [{'signature': 'UPX!', 'offset': 236}, {'signature': '$Info: This file is packed with the UPX', 'offset': 331095}]
