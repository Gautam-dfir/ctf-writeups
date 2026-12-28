# Reverse engineering report: `e13_wasm.wasm`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | WebAssembly (wasm) binary version 0x1 (MVP module) |
| Format | wasm |
| Size | 142 |
| SHA-256 | 81b233aa9a5fe486f94e67db02dc29857769e7d7e834686ad85b6d7a01c61570 |
| MD5 | ea2397633b74cbbe1da642ec868cca5e |
| Architecture | wasm32 -bit  |
| Entry point | - |
| main() | - |
| Language/compiler | wasm |
| Entropy | 5.0469 |
| Suspected category | encoding |
| Analysis time | 0.06 s (standard mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| medium | unverified | `flag{w4sm_x0r_42}` | wasm data[0]+0x0 (mem 0x400) | transformation search | 0x7d / 0x400 | xor 0x2a |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Single-byte / repeating-key XOR | encoding | 4.0 | low | signal transform_xor=True |
| WebAssembly | platform | 3.0 | medium | format wasm |

## 4. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `check` | 0x5 | 13.5 | bit/char arithmetic (1x); exported; name suggests validation; 1 xor |

Decompiled output: 1 file(s) in `decompiled/` – e.g. `e13_wasm.dcmp`

## 5. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x27 | - | export | `check` | - |

## 6. Relevant constants (with origin)

- `wasm data[0]+0x0 (mem 0x400)` (bytes, 17 bytes, VA 0x400): `4c464b4d515d1e594775521a58751e1857`

## 7. Binary structure & protections


| Section | VA | Offset | Size | Perm | Entropy |
|---|---|---|---|---|---|
| type | - | 0xa | 7 |  | 0 |
| function | - | 0x13 | 2 |  | 0 |
| memory | - | 0x17 | 3 |  | 0 |
| export | - | 0x1c | 18 |  | 0 |
| code | - | 0x30 | 68 |  | 0 |
| data | - | 0x76 | 24 |  | 0 |
| data[0]@mem1024 | 0x400 | 0x7d | 17 | rw- | 0 |

## 8. Hypotheses

- **xor-single** (low): Single-byte / repeating-key XOR
  - evidence: signal transform_xor=True
- **wasm** (medium): WebAssembly
  - evidence: format wasm

## 9. Investigation methodology (decision log)

**1. activate wasm_analysis** _(module wasm_analysis, outcome: pending)_
- Discovered: WebAssembly module (\0asm)
- Why it matters: WASM has typed functions, explicit imports/exports and data segments holding constants
- Evidence: format=wasm
- Expected: exports, data-segment strings, WAT and decompiled pseudo-C
- If it fails: read wasm2wat output manually, or wasm2c + gcc + Ghidra

## 10. Module status

| Module | State | Time (s) | Note |
|---|---|---|---|
| identification | ok |  |  |
| wasm_analysis | ok | 0.02 |  |
| flag_detection | ok |  |  |

## 11. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e13_wasm.wasm
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e13_wasm.wasm
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e13_wasm.wasm
wasm2wat --generate-names --fold-exprs --inline-exports /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e13_wasm.wasm
wasm-decompile /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e13_wasm.wasm
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e13_wasm.wasm
```

## 12. Manual next steps

1. Read wasm function check (line 5 of decompiled/e13_wasm.dcmp): bit/char arithmetic (1x); exported; name suggests validation
2. Read check @ 0x5 (score 13.5: bit/char arithmetic (1x); exported; name suggests validation). Ghidra: press G, enter 0x5. r2: `s 0x5; pdf`.
3. [xor-single] Find the key (immediate in the loop, or derive from known prefix 'flag{' ^ ciphertext)
4. [xor-single] Check key length by looking for i % N in the loop
5. [wasm] Find the exported check function and data segments; brute-force or solve

## 13. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
