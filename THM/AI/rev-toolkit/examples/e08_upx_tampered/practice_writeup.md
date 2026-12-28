# Practice writeup – e08_upx_tampered

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB executable, x86-64, version 1 (GNU/Linux), statically linked, no section header`.

Language indicators: c. Stripped: True.

Strings that stood out:

- `>{St4` at offset 0x659
- `{2x+` at offset 0x13d2
- `{lD{` at offset 0x21fe
- `I{A 2` at offset 0x2aad
- `Gn{[~K` at offset 0x2cc4
- `UU^{JM` at offset 0x2e09
- `>ǋT{;` at offset 0x3638
- `B{ig` at offset 0x3953

## Result

- `flag{upx_m4g1c_t4mp3r3d}` – transformation search (xor 0x6b), confidence medium, unverified

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. upx -d on a working copy (repair tampered magic if needed), then analyse the result – UPX signatures: [{'signature': '$Info: This file is packed with the UPX', 'offset': 331119}]
3. restore 'UPX!' in a working copy and retry upx -d – 'RVX!' appears 4x where UPX stores its 'UPX!' magic
