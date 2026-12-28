# Reverse engineering report: `t08_prng`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=8a8b56692cb16499442df4d88d33da952e9fefaf, for GNU/Linux 3.2.0, not stripped |
| Format | elf |
| Size | 16224 |
| SHA-256 | 8afe546745867f1fde60e67f536f629503fd23ccd01a188f53420ee12aee1233 |
| MD5 | 7a22f524888013690448711487bb49dd |
| Architecture | x86_64 64-bit little |
| Entry point | 0x10a0 |
| main() | 0x1189 |
| Language/compiler | c / GCC: (Debian 15.3.0-2) 15.3.0 |
| Stripped | False |
| Static | False |
| Entropy | 1.6936 |
| Suspected category | algorithm |
| Analysis time | 0.36 s (quick mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| medium | unverified | `flag{s33d3d_r4nd0m}` | referenced@0x2010 | transformation search | 0x2010 / 0x2010 | xor with glibc rand()&0xff, srand(1337), skipped 0 |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| PRNG-based puzzle (srand/rand) | algorithm | 3.0 | low | imports ['rand', 'srand'] |

## 4. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `main` | 0x1189 | 29.5 | references success message; reads input: __isoc23_scanf; checks length (strlen); 1 loop(s) |
| 2 | `register_tm_clones` | 0x1100 | 0.22 | bit shifts/rotations; (down-weighted: runtime/CRT name) |
| 3 | `frame_dummy` | 0x1180 | 0.06 | 1 loop(s); (down-weighted: runtime/CRT name) |

## 5. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x202f | 0x202f | .rodata | `Fail` | main |
| 0x2034 | 0x2034 | .rodata | `Correct!` | main |

## 6. Relevant constants (with origin)

- `.rodata+0x10` (bytes, 44 bytes, VA 0x2010): `8fa24e34cdd9f6e7ac607334be97321f4da9a7506173733a2000253633730046…`
- `stack-array@0x11f3` (stack-bytes, 8 bytes, VA 0x11f3): `0000000000000000`
- `referenced@0x2010` (bytes, 19 bytes, VA 0x2010): `8fa24e34cdd9f6e7ac607334be97321f4da9a7`
- `referenced@0x2010` (bytes, 25 bytes, VA 0x2010): `8fa24e34cdd9f6e7ac607334be97321f4da9a7506173733a20`
- `referenced@0x2010` (bytes, 76 bytes, VA 0x2010): `8fa24e34cdd9f6e7ac607334be97321f4da9a7506173733a2000253633730046…`
- `referenced@0x2023` (bytes, 7 bytes, VA 0x2023): `506173733a2000`
- `referenced@0x2023` (bytes, 6 bytes, VA 0x2023): `506173733a20`
- `referenced@0x2023` (bytes, 25 bytes, VA 0x2023): `506173733a200025363373004661696c00436f727265637421`
- `referenced@0x2023` (bytes, 19 bytes, VA 0x2023): `506173733a200025363373004661696c00436f`
- `referenced@0x2023` (bytes, 76 bytes, VA 0x2023): `506173733a200025363373004661696c00436f72726563742100000000011b03…`
- `referenced@0x202a` (bytes, 5 bytes, VA 0x202a): `2536337300`
- `referenced@0x202a` (bytes, 18 bytes, VA 0x202a): `25363373004661696c00436f727265637421`
- `referenced@0x202a` (bytes, 19 bytes, VA 0x202a): `25363373004661696c00436f72726563742100`
- `referenced@0x202a` (bytes, 76 bytes, VA 0x202a): `25363373004661696c00436f72726563742100000000011b033b2c0000000400…`
- `referenced@0x202f` (bytes, 5 bytes, VA 0x202f): `4661696c00`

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
| .note.gnu.build-id | 0x350 | 0x350 | 36 | R-- | 4.247 |
| .interp | 0x374 | 0x374 | 28 | R-- | 3.941 |
| .gnu.hash | 0x390 | 0x390 | 36 | R-- | 1.72 |
| .dynsym | 0x3b8 | 0x3b8 | 288 | R-- | 0.645 |
| .dynstr | 0x4d8 | 0x4d8 | 187 | R-- | 4.69 |
| .gnu.version | 0x594 | 0x594 | 24 | R-- | 1.272 |
| .gnu.version_r | 0x5b0 | 0x5b0 | 64 | R-- | 2.474 |
| .rela.dyn | 0x5f0 | 0x5f0 | 192 | R-- | 1.381 |
| .rela.plt | 0x6b0 | 0x6b0 | 144 | R-- | 1.112 |
| .init | 0x1000 | 0x1000 | 23 | R-X | 3.915 |
| .plt | 0x1020 | 0x1020 | 112 | R-X | 3.37 |
| .plt.got | 0x1090 | 0x1090 | 8 | R-X | 2.75 |
| .text | 0x10a0 | 0x10a0 | 462 | R-X | 5.36 |
| .fini | 0x1270 | 0x1270 | 9 | R-X | 2.503 |
| .rodata | 0x2000 | 0x2000 | 61 | R-- | 4.471 |
| .eh_frame_hdr | 0x2040 | 0x2040 | 44 | R-- | 3.163 |
| .eh_frame | 0x2070 | 0x2070 | 176 | R-- | 3.712 |
| .note.gnu.property | 0x2120 | 0x2120 | 32 | R-- | 2.055 |
| .note.ABI-tag | 0x2140 | 0x2140 | 32 | R-- | 1.561 |
| .init_array | 0x3dd0 | 0x2dd0 | 8 | RW- | 1.061 |
| .fini_array | 0x3dd8 | 0x2dd8 | 8 | RW- | 1.061 |
| .dynamic | 0x3de0 | 0x2de0 | 480 | RW- | 1.448 |
| .got | 0x3fc0 | 0x2fc0 | 40 | RW- | -0.0 |
| .got.plt | 0x3fe8 | 0x2fe8 | 72 | RW- | 1.236 |
| .data | 0x4030 | 0x3030 | 16 | RW- | 0.669 |
| .bss | 0x4040 | 0x3040 | 8 | RW- | 0.0 |
| .comment | 0x0 | 0x3040 | 30 | --- | 4.148 |
| .symtab | 0x0 | 0x3060 | 1008 | --- | 1.7 |
| .strtab | 0x0 | 0x3450 | 564 | --- | 4.927 |
| .shstrtab | 0x0 | 0x3684 | 282 | --- | 4.263 |

## 8. Hypotheses

- **prng** (medium): PRNG usage (srand/rand) – check whether the seed is constant or time-based
  - evidence: rand
  - evidence: srand
- **prng** (low): PRNG-based puzzle (srand/rand)
  - evidence: imports ['rand', 'srand']

## 9. Investigation methodology (decision log)

**1. activate elf_analysis** _(module elf_analysis, outcome: pending)_
- Discovered: ELF header (\x7fELF)
- Why it matters: ELF structure gives architecture, linking, symbols, imports and protections
- Evidence: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, Bu
- Expected: sections, imports (PLT map), protections, compiler & language indicators
- If it fails: use readelf -a / LIEF manually if pyelftools cannot parse a malformed header

**2. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets** _(module transformations, outcome: pending)_
- Discovered: 2 candidate byte arrays/constants in data sections
- Why it matters: encoded flags are usually stored as a byte array that the check transforms (xor/add/rol/base64) before comparing
- Evidence: .rodata+0x10 len=44 H=5.03; stack-array@0x11f3 len=8 H=None
- Expected: decoded flag candidates with exact transform chain
- If it fails: reconstruct the transform from decompiled code and use the Pipeline API / Z3

**3. Z3 bit-vector model (template generated for review)** _(module constraints, outcome: pending)_
- Discovered: arithmetic/bitwise-heavy validation (xor_loop)
- Why it matters: when each input byte is mixed with others, a constraint solver recovers the input faster than manual inversion
- Evidence: main: mul/div=0 xor=1 cmp=3; register_tm_clones: mul/div=0 xor=0 cmp=1; frame_dummy: mul/div=0 xor=0 cmp=0
- Expected: a model that satisfies all transcribed constraints
- If it fails: check sign/overflow semantics (use wider bit-vectors), split constraints, or use angr

**4. angr explore(find=success, avoid=failure) with symbolic stdin** _(module symbolic_analysis, outcome: skipped)_
- Discovered: success branch refs ['0x1254'], failure refs ['0x11dd', '0x1232']
- Why it matters: a single success path guarded by input-dependent branches is the textbook angr case
- Evidence: 8 functions; input via stdin; length from strlen compare: 19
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
| transformations | ok | 0.22 |  |
| constraints | ok |  |  |
| symbolic_analysis | ok |  |  |
| resource_extraction | ok |  |  |
| flag_detection | ok |  |  |

## 11. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t08_prng
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t08_prng
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t08_prng
checksec --output=json --file=/home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t08_prng
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t08_prng
```

## 12. Manual next steps

1. Edit constraints/z3_template.py (or spec_template.yaml) with the equations from the decompiled check, then run it. The tool will not invent equations it did not see.
2. Symbolic execution looks appropriate: review and run /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t08_prng/practice_solvers/angr_solve.py (or re-run with --symbolic).
3. Read main @ 0x1189 (score 29.5: references success message; reads input: __isoc23_scanf; checks length (strlen)). Ghidra: press G, enter 0x1189. r2: `s 0x1189; pdf`.
4. Read register_tm_clones @ 0x1100 (score 0.22: bit shifts/rotations; (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x1100. r2: `s 0x1100; pdf`.
5. Read frame_dummy @ 0x1180 (score 0.06: 1 loop(s); (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x1180. r2: `s 0x1180; pdf`.
6. Ghidra results unavailable – open the binary in the Ghidra GUI or run with --deep.
7. [prng] Find the srand argument: constant -> reproduce with transformations.glibc_rand(seed)
8. [prng] time(NULL) seed -> brute-force a time window, or reproduce via ctypes libc.srand()
9. [prng] Constant seed -> replay the sequence; time(NULL) seed -> brute-force the time window
10. [prng] Count rand() calls made before the keystream starts

## 13. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
