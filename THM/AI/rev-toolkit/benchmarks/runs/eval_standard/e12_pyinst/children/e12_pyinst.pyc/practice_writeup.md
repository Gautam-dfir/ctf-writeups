# Practice writeup – e12_pyinst.pyc

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `Byte-compiled Python module for CPython 3.14 (magic: 3627), timestamp-based, .py timestamp: Thu Jan  1 00:00:00 1970 UTC, .py size: 0 bytes`.

Language indicators: python 3.14. Stripped: None.

Strings that stood out:

- `flag: ` at offset 0x0
- `Correct!` at offset 0x0
- `Wrong!` at offset 0x0

## Locating the check

- `<module>` @ 0x1: mentions flag (1x); success message (1x); failure message (1x); base64 (1x)
- `verify` @ 0x4: base64 (2x)
- `<genexpr>` @ 0x7: 

## Result

- `flag{py1nst4ll3r_k3y}` – transformation search (base64 decode → repeating xor key=6b3379 (b'k3y') derived from known prefix b'flag{'), confidence medium, unverified

## Steps to reproduce

1. activate python_analysis – Python bytecode header (xx xx 0d 0a magic)
