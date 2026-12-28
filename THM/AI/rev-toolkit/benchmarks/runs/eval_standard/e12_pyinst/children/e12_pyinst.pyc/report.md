# Reverse engineering report: `e12_pyinst.pyc`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | Byte-compiled Python module for CPython 3.14 (magic: 3627), timestamp-based, .py timestamp: Thu Jan  1 00:00:00 1970 UTC, .py size: 0 bytes |
| Format | pyc |
| Size | 933 |
| SHA-256 | 7d26f7ec250b79edea2c5f0303d8a5ace2ff1f4d81b8dad229420d0e612d850a |
| MD5 | ca8890ee2f69a076a7b54b206f9c4283 |
| Architecture | python-bytecode -bit  |
| Entry point | - |
| main() | - |
| Language/compiler | python 3.14 |
| Entropy | 5.0293 |
| Suspected category | encoding |
| Analysis time | 2.57 s (standard mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| medium | unverified | `flag{py1nst4ll3r_k3y}` | pyc:<module>:str|base64 decode | transformation search | - / - | base64 decode → repeating xor key=6b3379 (b'k3y') derived from known prefix b'flag{' |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Single-byte / repeating-key XOR | encoding | 4.0 | low | signal transform_xor=True |
| Multiple encoding layers | encoding | 4.0 | low | signal multi_transform=True |
| Base64 / Base32 / hex encoding | encoding | 3.0 | medium | signal base_decoded=True |
| Python bytecode / PyInstaller | platform | 3.0 | medium | format pyc |

## 4. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `<module>` | 0x1 | 22.0 | mentions flag (1x); success message (1x); failure message (1x); base64 (1x) |
| 2 | `verify` | 0x4 | 6.24 | base64 (2x) |
| 3 | `<genexpr>` | 0x7 | 2.0 |  |

## 5. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x0 | - | co_consts | `flag: ` | - |
| 0x0 | - | co_consts | `Correct!` | - |
| 0x0 | - | co_consts | `Wrong!` | - |

## 6. Relevant constants (with origin)

- `pyc:<module>:str` (text, 28 bytes, VA -): `445638594445674a456749584745644e4231394b4757775357456f45`
- `pyc:<module>:str` (text, 6 bytes, VA -): `666c61673a20`
- `pyc:<module>:str` (text, 8 bytes, VA -): `436f727265637421`
- `pyc:<module>:str` (text, 6 bytes, VA -): `57726f6e6721`
- `pyc:verify:bytes` (key, 3 bytes, VA -): `6b3379`
- `pyc:<module>:str|base64 decode` (bytes, 21 bytes, VA -): `0d5f180c480912021718474d075f4a196c12584a04`

## 7. Binary structure & protections


## 8. Hypotheses

- **xor-single** (low): Single-byte / repeating-key XOR
  - evidence: signal transform_xor=True
- **multi-layer** (low): Multiple encoding layers
  - evidence: signal multi_transform=True
- **base64** (medium): Base64 / Base32 / hex encoding
  - evidence: signal base_decoded=True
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
| identification | ok | 0.01 |  |
| python_analysis | ok | 0.26 | python 3.14, 3 code objects, decompiled=False |
| flag_detection | ok |  |  |

## 11. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e12_pyinst/extracted_resources/pyinstaller/e12_pyinst.pyc
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e12_pyinst/extracted_resources/pyinstaller/e12_pyinst.pyc
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e12_pyinst/extracted_resources/pyinstaller/e12_pyinst.pyc
pydisasm /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e12_pyinst/extracted_resources/pyinstaller/e12_pyinst.pyc
pycdc --help
```

## 12. Manual next steps

1. No working decompiler for Python 3.14 on this system: read disassembly/e12_pyinst.pydis (xdis), or install pycdc (Decompyle++) / use pylingual offline copy.
2. Read <module> @ 0x1 (score 22.0: mentions flag (1x); success message (1x); failure message (1x)). Ghidra: press G, enter 0x1. r2: `s 0x1; pdf`.
3. Read verify @ 0x4 (score 6.24: base64 (2x)). Ghidra: press G, enter 0x4. r2: `s 0x4; pdf`.
4. Read <genexpr> @ 0x7 (score 2.0: ). Ghidra: press G, enter 0x7. r2: `s 0x7; pdf`.
5. [xor-single] Find the key (immediate in the loop, or derive from known prefix 'flag{' ^ ciphertext)
6. [xor-single] Check key length by looking for i % N in the loop
7. [multi-layer] Recover each layer in order; validate the pipeline forward on a known input
8. [base64] Decode repeatedly – flags are sometimes nested several layers deep
9. [python-bytecode] Extract archive, fix pyc header, decompile or read disassembly

## 13. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
