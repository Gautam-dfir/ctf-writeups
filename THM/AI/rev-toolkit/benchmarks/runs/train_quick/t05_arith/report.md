# Reverse engineering report: `t05_arith`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=a917da9fd333cc338332fa75908dc8ac477762af, for GNU/Linux 3.2.0, not stripped |
| Format | elf |
| Size | 16176 |
| SHA-256 | 435dafc366df159b228511fdc0dd6d391fe32a11f2198a3453d258493b4d88eb |
| MD5 | 1825e534fe3255b75ff6ae7e5760188b |
| Architecture | x86_64 64-bit little |
| Entry point | 0x1080 |
| main() | 0x119a |
| Language/compiler | c / GCC: (Debian 15.3.0-2) 15.3.0 |
| Stripped | False |
| Static | False |
| Entropy | 1.7071 |
| Suspected category | encoding |
| Analysis time | 0.36 s (quick mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| medium | unverified | `flag{r0t4t3_4nd_4dd}` | referenced@0x2010 | transformation search | 0x2010 / 0x2010 | ror 3 → sub 0x07 |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Multiple encoding layers | encoding | 4.0 | low | signal multi_transform=True |
| ASCII arithmetic (add/sub constants per character) | basic | 3.0 | low | signal transform_add=True |

## 4. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `main` | 0x119a | 34.5 | references success message; references prompt/password string; reads input: __isoc23_scanf; checks length (strlen) |
| 2 | `rol8` | 0x1169 | 0.6 | bit shifts/rotations |
| 3 | `register_tm_clones` | 0x10e0 | 0.22 | bit shifts/rotations; (down-weighted: runtime/CRT name) |
| 4 | `frame_dummy` | 0x1160 | 0.06 | 1 loop(s); (down-weighted: runtime/CRT name) |

## 5. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x2021 | 0x2021 | .rodata | `[[$Input: ` | main |
| 0x2031 | 0x2031 | .rodata | `Invalid` | main |
| 0x2039 | 0x2039 | .rodata | `Success!` | main |

## 6. Relevant constants (with origin)

- `.rodata+0x10` (bytes, 49 bytes, VA 0x2010): `6b9b437314cbb9dbd9dbd133d9ab5b33d95b5b24496e7075743a200025363373…`
- `stack-array@0x11f9` (stack-bytes, 8 bytes, VA 0x11f9): `0000000000000000`
- `referenced@0x2010` (bytes, 11 bytes, VA 0x2010): `6b9b437314cbb9dbd9dbd1`
- `referenced@0x2010` (bytes, 40 bytes, VA 0x2010): `6b9b437314cbb9dbd9dbd133d9ab5b33d95b5b24496e7075743a200025363373…`
- `referenced@0x2010` (bytes, 20 bytes, VA 0x2010): `6b9b437314cbb9dbd9dbd133d9ab5b33d95b5b24`
- `referenced@0x2010` (bytes, 27 bytes, VA 0x2010): `6b9b437314cbb9dbd9dbd133d9ab5b33d95b5b24496e7075743a20`
- `referenced@0x2010` (bytes, 80 bytes, VA 0x2010): `6b9b437314cbb9dbd9dbd133d9ab5b33d95b5b24496e7075743a200025363373…`
- `referenced@0x2021` (bytes, 11 bytes, VA 0x2021): `5b5b24496e7075743a2000`
- `referenced@0x2021` (bytes, 40 bytes, VA 0x2021): `5b5b24496e7075743a20002536337300496e76616c6964005375636365737321…`
- `referenced@0x2021` (bytes, 20 bytes, VA 0x2021): `5b5b24496e7075743a20002536337300496e7661`
- `referenced@0x2021` (bytes, 10 bytes, VA 0x2021): `5b5b24496e7075743a20`
- `referenced@0x2021` (bytes, 32 bytes, VA 0x2021): `5b5b24496e7075743a20002536337300496e76616c6964005375636365737321`
- `referenced@0x2021` (bytes, 80 bytes, VA 0x2021): `5b5b24496e7075743a20002536337300496e76616c6964005375636365737321…`
- `referenced@0x202c` (bytes, 5 bytes, VA 0x202c): `2536337300`
- `referenced@0x202c` (bytes, 40 bytes, VA 0x202c): `2536337300496e76616c6964005375636365737321000000011b033b30000000…`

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
| .note.gnu.build-id | 0x350 | 0x350 | 36 | R-- | 4.136 |
| .interp | 0x374 | 0x374 | 28 | R-- | 3.941 |
| .gnu.hash | 0x390 | 0x390 | 36 | R-- | 1.72 |
| .dynsym | 0x3b8 | 0x3b8 | 240 | R-- | 0.629 |
| .dynstr | 0x4a8 | 0x4a8 | 181 | R-- | 4.69 |
| .gnu.version | 0x55e | 0x55e | 20 | R-- | 1.257 |
| .gnu.version_r | 0x578 | 0x578 | 64 | R-- | 2.474 |
| .rela.dyn | 0x5b8 | 0x5b8 | 192 | R-- | 1.395 |
| .rela.plt | 0x678 | 0x678 | 96 | R-- | 1.069 |
| .init | 0x1000 | 0x1000 | 23 | R-X | 3.915 |
| .plt | 0x1020 | 0x1020 | 80 | R-X | 3.292 |
| .plt.got | 0x1070 | 0x1070 | 8 | R-X | 2.75 |
| .text | 0x1080 | 0x1080 | 496 | R-X | 5.429 |
| .fini | 0x1270 | 0x1270 | 9 | R-X | 2.503 |
| .rodata | 0x2000 | 0x2000 | 66 | R-- | 4.418 |
| .eh_frame_hdr | 0x2044 | 0x2044 | 52 | R-- | 3.172 |
| .eh_frame | 0x2078 | 0x2078 | 204 | R-- | 3.743 |
| .note.gnu.property | 0x2148 | 0x2148 | 32 | R-- | 2.055 |
| .note.ABI-tag | 0x2168 | 0x2168 | 32 | R-- | 1.561 |
| .init_array | 0x3dd0 | 0x2dd0 | 8 | RW- | 1.061 |
| .fini_array | 0x3dd8 | 0x2dd8 | 8 | RW- | 1.061 |
| .dynamic | 0x3de0 | 0x2de0 | 480 | RW- | 1.456 |
| .got | 0x3fc0 | 0x2fc0 | 40 | RW- | -0.0 |
| .got.plt | 0x3fe8 | 0x2fe8 | 56 | RW- | 1.127 |
| .data | 0x4020 | 0x3020 | 16 | RW- | 0.669 |
| .bss | 0x4030 | 0x3030 | 8 | RW- | 0.0 |
| .comment | 0x0 | 0x3030 | 30 | --- | 4.148 |
| .symtab | 0x0 | 0x3050 | 984 | --- | 1.771 |
| .strtab | 0x0 | 0x3428 | 552 | --- | 4.917 |
| .shstrtab | 0x0 | 0x3650 | 282 | --- | 4.263 |

## 8. Hypotheses

- **multi-layer** (low): Multiple encoding layers
  - evidence: signal multi_transform=True
- **ascii-arithmetic** (low): ASCII arithmetic (add/sub constants per character)
  - evidence: signal transform_add=True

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
- Evidence: .rodata+0x10 len=49 H=4.86; stack-array@0x11f9 len=8 H=None
- Expected: decoded flag candidates with exact transform chain
- If it fails: reconstruct the transform from decompiled code and use the Pipeline API / Z3

**3. angr explore(find=success, avoid=failure) with symbolic stdin** _(module symbolic_analysis, outcome: skipped)_
- Discovered: success branch refs ['0x125a'], failure refs ['0x11e3', '0x1238']
- Why it matters: a single success path guarded by input-dependent branches is the textbook angr case
- Evidence: 9 functions; input via stdin; length from strlen compare: 20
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
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t05_arith
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t05_arith
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t05_arith
checksec --output=json --file=/home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t05_arith
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t05_arith
```

## 12. Manual next steps

1. Symbolic execution looks appropriate: review and run /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t05_arith/practice_solvers/angr_solve.py (or re-run with --symbolic).
2. Read main @ 0x119a (score 34.5: references success message; references prompt/password string; reads input: __isoc23_scanf). Ghidra: press G, enter 0x119a. r2: `s 0x119a; pdf`.
3. Read rol8 @ 0x1169 (score 0.6: bit shifts/rotations). Ghidra: press G, enter 0x1169. r2: `s 0x1169; pdf`.
4. Read register_tm_clones @ 0x10e0 (score 0.22: bit shifts/rotations; (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x10e0. r2: `s 0x10e0; pdf`.
5. Ghidra results unavailable – open the binary in the Ghidra GUI or run with --deep.
6. [multi-layer] Recover each layer in order; validate the pipeline forward on a known input
7. [ascii-arithmetic] Recover the constant; apply the inverse (sub for add)

## 13. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
