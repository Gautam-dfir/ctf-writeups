# Practice writeup – e12_pyinst

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=fcaa27fcfd2016454056528c3d85edfedb0fd5b5, for GNU/Linux 3.2.0, stripped`.

Language indicators: python-pyinstaller. Stripped: True.

Strings that stood out:

- `[]A\A]A^A_À{` at offset 0x6dbd
- `{8Hǃ`P` at offset 0x9024
- `{([]A\A]A^` at offset 0x90e5
- `Failed to read cookie!` at offset 0xb034
- `PyRun_SimpleStringFlags` at offset 0xb357
- `Tk_GetNumMainWindows` at offset 0xb649
- `Failed to extract entry: %s.` at offset 0xb6ba
- `pyi-python-flag` at offset 0xb786

## Result

- `flag{py1nst4ll3r_k3y}` – transformation search (base64 decode → repeating xor key=6b3379 (b'k3y') derived from known prefix b'flag{'), confidence medium, unverified

## Steps to reproduce

1. activate elf_analysis – ELF header (\x7fELF)
2. parse CArchive TOC, extract entry-point .pyc and PYZ modules without executing – PyInstaller markers (MEI cookie / pyi strings)
