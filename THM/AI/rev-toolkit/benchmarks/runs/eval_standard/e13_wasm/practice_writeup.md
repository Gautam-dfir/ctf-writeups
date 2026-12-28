# Practice writeup – e13_wasm.wasm

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `WebAssembly (wasm) binary version 0x1 (MVP module)`.

Language indicators: wasm. Stripped: None.

Strings that stood out:

- `check` at offset 0x27

## Locating the check

- `check` @ 0x5: bit/char arithmetic (1x); exported; name suggests validation; 1 xor

## Result

- `flag{w4sm_x0r_42}` – transformation search (xor 0x2a), confidence medium, unverified

## Steps to reproduce

1. activate wasm_analysis – WebAssembly module (\0asm)
