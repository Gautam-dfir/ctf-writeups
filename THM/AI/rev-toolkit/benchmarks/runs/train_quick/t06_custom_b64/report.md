# Reverse engineering report: `t06_custom_b64`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=14f9c503f0c84040f9dfaff2d509fe07e13b4b6d, for GNU/Linux 3.2.0, not stripped |
| Format | elf |
| Size | 16256 |
| SHA-256 | 05ec3220d67d0db050964073a191ea6afa2bde7c99595bc63c7f4da938af093f |
| MD5 | 884db92bb4a5972824baf8d611afc009 |
| Architecture | x86_64 64-bit little |
| Entry point | 0x1090 |
| main() | 0x1457 |
| Language/compiler | c / GCC: (Debian 15.3.0-2) 15.3.0 |
| Stripped | False |
| Static | False |
| Entropy | 2.1118 |
| Suspected category | encoding |
| Analysis time | 0.31 s (quick mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| medium | unverified | `flag{cust0m_b64_alph4b3t}` | string@0x2080 | custom base64 alphabet decode | 0x2080 / 0x2080 | custom b64 alphabet ZYXWVUTSRQPONMLK... |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Custom Base64 alphabet | encoding | 5.0 | medium | signal custom_alphabet=True; signal shift_rot=True |
| Password comparison via libc compare | basic | 3.0 | low | imports ['strcmp'] |

## 4. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `main` | 0x1457 | 55.0 | references success message; references failure message; references flag-like string; calls compare function(s): strcmp |
| 2 | `enc` | 0x1179 | 3.5 | bit shifts/rotations; 1 loop(s) |
| 3 | `register_tm_clones` | 0x10f0 | 0.22 | bit shifts/rotations; (down-weighted: runtime/CRT name) |
| 4 | `frame_dummy` | 0x1170 | 0.06 | 1 loop(s); (down-weighted: runtime/CRT name) |

## 5. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x20a5 | 0x20a5 | .rodata | `Flag: ` | main |
| 0x20b2 | 0x20b2 | .rodata | `Correct!` | main |
| 0x20bb | 0x20bb | .rodata | `Wrong!` | main |

## 6. Relevant constants (with origin)

- `.rodata+0x20` (bytes, 64 bytes, VA 0x2020): `5a595857565554535251504f4e4d4c4b4a4948474645444342417a7978777675…`
- `.rodata+0x80` (bytes, 65 bytes, VA 0x2080): `416e63734136677177434d394e54387542714239433755687854743942714d39…`
- `stack-array@0x1189` (stack-bytes, 16 bytes, VA 0x1189): `00000000000000000000000000000000`
- `referenced@0x20a5` (bytes, 7 bytes, VA 0x20a5): `466c61673a2000`
- `referenced@0x20a5` (bytes, 6 bytes, VA 0x20a5): `466c61673a20`
- `referenced@0x20a5` (bytes, 28 bytes, VA 0x20a5): `466c61673a2000253132377300436f7272656374210057726f6e6721`
- `referenced@0x20ac` (bytes, 6 bytes, VA 0x20ac): `253132377300`
- `referenced@0x20ac` (bytes, 21 bytes, VA 0x20ac): `253132377300436f7272656374210057726f6e6721`
- `referenced@0x2080` (bytes, 37 bytes, VA 0x2080): `416e63734136677177434d394e54387542714239433755687854743942714d39…`
- `referenced@0x2080` (bytes, 36 bytes, VA 0x2080): `416e63734136677177434d394e54387542714239433755687854743942714d39…`
- `referenced@0x20b2` (bytes, 9 bytes, VA 0x20b2): `436f72726563742100`
- `referenced@0x20b2` (bytes, 8 bytes, VA 0x20b2): `436f727265637421`
- `referenced@0x20b2` (bytes, 15 bytes, VA 0x20b2): `436f7272656374210057726f6e6721`
- `referenced@0x20bb` (bytes, 164 bytes, VA 0x20bb): `57726f6e6721000000011b033b30000000050000005cefffff7c000000bcefff…`
- `referenced@0x20bb` (bytes, 6 bytes, VA 0x20bb): `57726f6e6721`

## 7. Binary structure & protections

| Protection | Value |
|---|---|
| PIE | True |
| NX | True |
| Canary | False |
| RELRO | partial |
| FORTIFY | False |
| Stripped | False |
| Static | False |
| Debug info | False |
| RWX segments | [] |

_For reversing, Stripped/Static/Debug-info/TLS-callbacks matter; NX, canary, RELRO, CFG are exploitation mitigations and can be ignored when reconstructing validation logic._

| Section | VA | Offset | Size | Perm | Entropy |
|---|---|---|---|---|---|
| .note.gnu.build-id | 0x350 | 0x350 | 36 | R-- | 4.025 |
| .interp | 0x374 | 0x374 | 28 | R-- | 3.941 |
| .gnu.hash | 0x390 | 0x390 | 36 | R-- | 1.72 |
| .dynsym | 0x3b8 | 0x3b8 | 264 | R-- | 0.638 |
| .dynstr | 0x4c0 | 0x4c0 | 188 | R-- | 4.697 |
| .gnu.version | 0x57c | 0x57c | 22 | R-- | 1.268 |
| .gnu.version_r | 0x598 | 0x598 | 64 | R-- | 2.474 |
| .rela.dyn | 0x5d8 | 0x5d8 | 192 | R-- | 1.381 |
| .rela.plt | 0x698 | 0x698 | 120 | R-- | 1.077 |
| .init | 0x1000 | 0x1000 | 23 | R-X | 3.915 |
| .plt | 0x1020 | 0x1020 | 96 | R-X | 3.334 |
| .plt.got | 0x1080 | 0x1080 | 8 | R-X | 2.75 |
| .text | 0x1090 | 0x1090 | 1122 | R-X | 5.349 |
| .fini | 0x14f4 | 0x14f4 | 9 | R-X | 2.503 |
| .rodata | 0x2000 | 0x2000 | 194 | R-- | 4.819 |
| .eh_frame_hdr | 0x20c4 | 0x20c4 | 52 | R-- | 3.158 |
| .eh_frame | 0x20f8 | 0x20f8 | 204 | R-- | 3.813 |
| .note.gnu.property | 0x21c8 | 0x21c8 | 32 | R-- | 2.055 |
| .note.ABI-tag | 0x21e8 | 0x21e8 | 32 | R-- | 1.561 |
| .init_array | 0x3dd0 | 0x2dd0 | 8 | RW- | 1.061 |
| .fini_array | 0x3dd8 | 0x2dd8 | 8 | RW- | 1.061 |
| .dynamic | 0x3de0 | 0x2de0 | 480 | RW- | 1.448 |
| .got | 0x3fc0 | 0x2fc0 | 40 | RW- | -0.0 |
| .got.plt | 0x3fe8 | 0x2fe8 | 64 | RW- | 1.187 |
| .data | 0x4028 | 0x3028 | 16 | RW- | 0.669 |
| .bss | 0x4038 | 0x3038 | 8 | RW- | 0.0 |
| .comment | 0x0 | 0x3038 | 30 | --- | 4.148 |
| .symtab | 0x0 | 0x3058 | 1032 | --- | 1.804 |
| .strtab | 0x0 | 0x3460 | 580 | --- | 4.942 |
| .shstrtab | 0x0 | 0x36a4 | 282 | --- | 4.263 |

## 8. Hypotheses

- **custom-base64** (medium): Custom Base64 alphabet
  - evidence: signal custom_alphabet=True
  - evidence: signal shift_rot=True
- **password-compare** (low): Password comparison via libc compare
  - evidence: imports ['strcmp']

## 9. Investigation methodology (decision log)

**1. activate elf_analysis** _(module elf_analysis, outcome: pending)_
- Discovered: ELF header (\x7fELF)
- Why it matters: ELF structure gives architecture, linking, symbols, imports and protections
- Evidence: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, Bu
- Expected: sections, imports (PLT map), protections, compiler & language indicators
- If it fails: use readelf -a / LIEF manually if pyelftools cannot parse a malformed header

**2. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets** _(module transformations, outcome: pending)_
- Discovered: 3 candidate byte arrays/constants in data sections
- Why it matters: encoded flags are usually stored as a byte array that the check transforms (xor/add/rol/base64) before comparing
- Evidence: .rodata+0x20 len=64 H=6.0; .rodata+0x80 len=65 H=5.04; stack-array@0x1189 len=16 H=None
- Expected: decoded flag candidates with exact transform chain
- If it fails: reconstruct the transform from decompiled code and use the Pipeline API / Z3

**3. Z3 bit-vector model (template generated for review)** _(module constraints, outcome: pending)_
- Discovered: arithmetic/bitwise-heavy validation (shift_rot)
- Why it matters: when each input byte is mixed with others, a constraint solver recovers the input faster than manual inversion
- Evidence: main: mul/div=0 xor=0 cmp=1; enc: mul/div=0 xor=0 cmp=3; register_tm_clones: mul/div=0 xor=0 cmp=1
- Expected: a model that satisfies all transcribed constraints
- If it fails: check sign/overflow semantics (use wider bit-vectors), split constraints, or use angr

**4. angr explore(find=success, avoid=failure) with symbolic stdin** _(module symbolic_analysis, outcome: skipped)_
- Discovered: success branch refs ['0x14d3'], failure refs ['0x14dc']
- Why it matters: a single success path guarded by input-dependent branches is the textbook angr case
- Evidence: 9 functions; input via stdin; length unknown (default 40)
- Expected: concrete input that reaches the success message
- If it fails: path explosion/unsupported calls -> hook functions, constrain length/charset, or use Z3 on the transcribed check

## 10. Module status

| Module | State | Time (s) | Note |
|---|---|---|---|
| identification | ok | 0.01 |  |
| elf_analysis | ok | 0.1 |  |
| packing_detection | ok |  |  |
| strings | ok |  |  |
| decode_strings | ok |  |  |
| data_blobs | ok |  |  |
| stack_strings | ok |  |  |
| static_capstone | ok |  |  |
| ghidra | skipped |  | quick mode |
| radare2 | skipped |  | quick mode |
| transformations | ok | 0.17 |  |
| constraints | ok |  |  |
| symbolic_analysis | ok |  |  |
| resource_extraction | ok |  |  |
| flag_detection | ok |  |  |

## 11. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t06_custom_b64
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t06_custom_b64
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t06_custom_b64
checksec --output=json --file=/home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t06_custom_b64
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t06_custom_b64
```

## 12. Manual next steps

1. Edit constraints/z3_template.py (or spec_template.yaml) with the equations from the decompiled check, then run it. The tool will not invent equations it did not see.
2. Symbolic execution looks appropriate: review and run /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t06_custom_b64/practice_solvers/angr_solve.py (or re-run with --symbolic).
3. Read main @ 0x1457 (score 55.0: references success message; references failure message; references flag-like string). Ghidra: press G, enter 0x1457. r2: `s 0x1457; pdf`.
4. Read enc @ 0x1179 (score 3.5: bit shifts/rotations; 1 loop(s)). Ghidra: press G, enter 0x1179. r2: `s 0x1179; pdf`.
5. Read register_tm_clones @ 0x10f0 (score 0.22: bit shifts/rotations; (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x10f0. r2: `s 0x10f0; pdf`.
6. Ghidra results unavailable – open the binary in the Ghidra GUI or run with --deep.
7. [custom-base64] Extract the 64-char alphabet from .rodata
8. [custom-base64] Translate ciphertext to the standard alphabet, then standard-decode; loop if nested
9. [password-compare] Find callers of the compare function (imports.csv / cross_references.json)
10. [password-compare] Determine what the second argument is built from (constant, decoded buffer, computed)

## 13. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
