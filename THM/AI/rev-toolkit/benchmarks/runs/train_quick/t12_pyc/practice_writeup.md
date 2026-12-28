# Practice writeup – t12_pyc.pyc

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `Byte-compiled Python module for CPython 3.14 (magic: 3627), timestamp-based, .py timestamp: Sat Dec  5 15:14:30 2026 UTC, .py size: 361 bytes`.

Language indicators: python 3.14. Stripped: None.

Strings that stood out:

- `flag: ` at offset 0x0
- `Correct!` at offset 0x0
- `Wrong!` at offset 0x0

## Locating the check

- `<module>` @ 0x1: mentions flag (1x); success message (1x); failure message (1x); password/secret (1x)
- `check` @ 0x4: password/secret (1x)
- `<genexpr>` @ 0x7: password/secret (1x)

## Result

- `flag{pyth0n_byt3c0d3}` – transformation search (xor 0x37), confidence medium, unverified

## Steps to reproduce

1. activate python_analysis – Python bytecode header (xx xx 0d 0a magic)
