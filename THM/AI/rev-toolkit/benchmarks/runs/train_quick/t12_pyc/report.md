# Reverse engineering report: `t12_pyc.pyc`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | Byte-compiled Python module for CPython 3.14 (magic: 3627), timestamp-based, .py timestamp: Sat Dec  5 15:14:30 2026 UTC, .py size: 361 bytes |
| Format | pyc |
| Size | 1143 |
| SHA-256 | b38df1b816506cc60f83094380a5ea7cb7994e084273504236ac690874565877 |
| MD5 | 6928f0edf77b70533a7a58d1b36a0711 |
| Architecture | python-bytecode -bit  |
| Entry point | - |
| main() | - |
| Language/compiler | python 3.14 |
| Entropy | 5.0148 |
| Suspected category | encoding |
| Analysis time | 0.27 s (quick mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| medium | unverified | `flag{pyth0n_byt3c0d3}` | pyc:<module>:tuple | transformation search | - / - | xor 0x37 |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Single-byte / repeating-key XOR | encoding | 4.0 | low | signal transform_xor=True |
| Python bytecode / PyInstaller | platform | 3.0 | medium | format pyc |

## 4. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `<module>` | 0x1 | 26.0 | mentions flag (1x); success message (1x); failure message (1x); password/secret (1x) |
| 2 | `check` | 0x4 | 6.0 | password/secret (1x) |
| 3 | `<genexpr>` | 0x7 | 6.0 | password/secret (1x) |

## 5. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x0 | - | co_consts | `flag: ` | - |
| 0x0 | - | co_consts | `Correct!` | - |
| 0x0 | - | co_consts | `Wrong!` | - |

## 6. Relevant constants (with origin)

- `pyc:<module>:tuple` (bytes, 21 bytes, VA -): `515b56504c474e435f075968554e4304540753044a`
- `pyc:<module>:str` (text, 8 bytes, VA -): `5f5f6d61696e5f5f`
- `pyc:<module>:str` (text, 6 bytes, VA -): `666c61673a20`
- `pyc:<module>:str` (text, 8 bytes, VA -): `436f727265637421`
- `pyc:<module>:str` (text, 6 bytes, VA -): `57726f6e6721`

## 7. Binary structure & protections


## 8. Hypotheses

- **xor-single** (low): Single-byte / repeating-key XOR
  - evidence: signal transform_xor=True
- **python-bytecode** (medium): Python bytecode / PyInstaller
  - evidence: format pyc

## 9. Investigation methodology (decision log)

**1. activate python_analysis** _(module python_analysis, outcome: pending)_
- Discovered: Python bytecode header (xx xx 0d 0a magic)
- Why it matters: pyc files contain the program's code objects; constants and bytecode reveal the check
- Evidence: format=pyc; python bytecode magic for 3.14rc3
- Expected: disassembly + constants + (if supported) decompiled source
- If it fails: fall back to xdis disassembly / pycdas and read bytecode manually

## 10. Module status

| Module | State | Time (s) | Note |
|---|---|---|---|
| identification | ok | 0.02 |  |
| python_analysis | ok | 0.22 | python 3.14, 3 code objects, decompiled=False |
| flag_detection | ok |  |  |

## 11. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t12_pyc.pyc
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t12_pyc.pyc
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t12_pyc.pyc
pydisasm /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t12_pyc.pyc
pycdc --help
```

## 12. Manual next steps

1. No working decompiler for Python 3.14 on this system: read disassembly/t12_pyc.pydis (xdis), or install pycdc (Decompyle++) / use pylingual offline copy.
2. Read <module> @ 0x1 (score 26.0: mentions flag (1x); success message (1x); failure message (1x)). Ghidra: press G, enter 0x1. r2: `s 0x1; pdf`.
3. Read check @ 0x4 (score 6.0: password/secret (1x)). Ghidra: press G, enter 0x4. r2: `s 0x4; pdf`.
4. Read <genexpr> @ 0x7 (score 6.0: password/secret (1x)). Ghidra: press G, enter 0x7. r2: `s 0x7; pdf`.
5. [xor-single] Find the key (immediate in the loop, or derive from known prefix 'flag{' ^ ciphertext)
6. [xor-single] Check key length by looking for i % N in the loop
7. [python-bytecode] Extract archive, fix pyc header, decompile or read disassembly

## 13. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
