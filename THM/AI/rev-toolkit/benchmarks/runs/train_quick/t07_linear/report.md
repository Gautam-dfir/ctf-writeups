# Reverse engineering report: `t07_linear`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=e9a9d58a9ec87404841cc4dc922466835e62f67a, for GNU/Linux 3.2.0, not stripped |
| Format | elf |
| Size | 16120 |
| SHA-256 | 3c5c7fddbba750b3cc7f14b21f60d0020a0c427b22260d75826291ae55f9833e |
| MD5 | 92bb3b353f240a86393486109bb37270 |
| Architecture | x86_64 64-bit little |
| Entry point | 0x1080 |
| main() | 0x1169 |
| Language/compiler | c / GCC: (Debian 15.3.0-2) 15.3.0 |
| Stripped | False |
| Static | False |
| Entropy | 1.7887 |
| Suspected category | algorithm |
| Analysis time | 0.31 s (quick mode) |

## 2. Flag candidates

No flag candidates found automatically. See *Manual next steps*.

## 3. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Linear equations / matrix transformation | algorithm | 3.0 | low | signal arith_heavy=True |

## 4. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `main` | 0x1169 | 45.8 | references success message; references failure message; references prompt/password string; reads input: __isoc23_scanf |
| 2 | `register_tm_clones` | 0x10e0 | 0.22 | bit shifts/rotations; (down-weighted: runtime/CRT name) |
| 3 | `frame_dummy` | 0x1160 | 0.06 | 1 loop(s); (down-weighted: runtime/CRT name) |

## 5. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x2004 | 0x2004 | .rodata | `Enter key: ` | main |
| 0x2015 | 0x2015 | .rodata | `Wrong length` | main |
| 0x2022 | 0x2022 | .rodata | `Correct!` | main |
| 0x202b | 0x202b | .rodata | `Wrong!` | main |

## 6. Relevant constants (with origin)

- `.rodata+0x0` (bytes, 49 bytes, VA 0x2000): `01000200456e746572206b65793a2000253633730057726f6e67206c656e6774…`
- `stack-array@0x11d2` (stack-bytes, 32 bytes, VA 0x11d2): `0100000001000000010000000100000001000000010000000100000001000000`
- `referenced@0x2004` (bytes, 12 bytes, VA 0x2004): `456e746572206b65793a2000`
- `referenced@0x2004` (bytes, 16 bytes, VA 0x2004): `456e746572206b65793a200025363373`
- `referenced@0x2004` (bytes, 8 bytes, VA 0x2004): `456e746572206b65`
- `referenced@0x2004` (bytes, 11 bytes, VA 0x2004): `456e746572206b65793a20`
- `referenced@0x2004` (bytes, 45 bytes, VA 0x2004): `456e746572206b65793a2000253633730057726f6e67206c656e67746800436f…`
- `referenced@0x2004` (bytes, 32 bytes, VA 0x2004): `456e746572206b65793a2000253633730057726f6e67206c656e67746800436f`
- `referenced@0x2010` (bytes, 5 bytes, VA 0x2010): `2536337300`
- `referenced@0x2010` (bytes, 16 bytes, VA 0x2010): `253633730057726f6e67206c656e6774`
- `referenced@0x2010` (bytes, 8 bytes, VA 0x2010): `253633730057726f`
- `referenced@0x2010` (bytes, 33 bytes, VA 0x2010): `253633730057726f6e67206c656e67746800436f7272656374210057726f6e67…`
- `referenced@0x2010` (bytes, 32 bytes, VA 0x2010): `253633730057726f6e67206c656e67746800436f7272656374210057726f6e67`
- `referenced@0x2015` (bytes, 13 bytes, VA 0x2015): `57726f6e67206c656e67746800`
- `referenced@0x2015` (bytes, 16 bytes, VA 0x2015): `57726f6e67206c656e67746800436f72`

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
| .note.gnu.build-id | 0x350 | 0x350 | 36 | R-- | 4.192 |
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
| .text | 0x1080 | 0x1080 | 688 | R-X | 5.628 |
| .fini | 0x1330 | 0x1330 | 9 | R-X | 2.503 |
| .rodata | 0x2000 | 0x2000 | 50 | R-- | 4.238 |
| .eh_frame_hdr | 0x2034 | 0x2034 | 44 | R-- | 3.163 |
| .eh_frame | 0x2060 | 0x2060 | 172 | R-- | 3.647 |
| .note.gnu.property | 0x2110 | 0x2110 | 32 | R-- | 2.055 |
| .note.ABI-tag | 0x2130 | 0x2130 | 32 | R-- | 1.561 |
| .init_array | 0x3dd0 | 0x2dd0 | 8 | RW- | 1.061 |
| .fini_array | 0x3dd8 | 0x2dd8 | 8 | RW- | 1.061 |
| .dynamic | 0x3de0 | 0x2de0 | 480 | RW- | 1.456 |
| .got | 0x3fc0 | 0x2fc0 | 40 | RW- | -0.0 |
| .got.plt | 0x3fe8 | 0x2fe8 | 56 | RW- | 1.127 |
| .data | 0x4020 | 0x3020 | 16 | RW- | 0.669 |
| .bss | 0x4030 | 0x3030 | 8 | RW- | 0.0 |
| .comment | 0x0 | 0x3030 | 30 | --- | 4.148 |
| .symtab | 0x0 | 0x3050 | 936 | --- | 1.736 |
| .strtab | 0x0 | 0x33f8 | 544 | --- | 4.914 |
| .shstrtab | 0x0 | 0x3618 | 282 | --- | 4.263 |

## 8. Hypotheses

- **linear-equations** (low): Linear equations / matrix transformation
  - evidence: signal arith_heavy=True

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
- Evidence: .rodata+0x0 len=49 H=4.26; stack-array@0x11d2 len=32 H=None
- Expected: decoded flag candidates with exact transform chain
- If it fails: reconstruct the transform from decompiled code and use the Pipeline API / Z3

**3. Z3 bit-vector model (template generated for review)** _(module constraints, outcome: pending)_
- Discovered: arithmetic/bitwise-heavy validation (arith_heavy, shift_rot)
- Why it matters: when each input byte is mixed with others, a constraint solver recovers the input faster than manual inversion
- Evidence: main: mul/div=2 xor=0 cmp=9; register_tm_clones: mul/div=0 xor=0 cmp=1; frame_dummy: mul/div=0 xor=0 cmp=0
- Expected: a model that satisfies all transcribed constraints
- If it fails: check sign/overflow semantics (use wider bit-vectors), split constraints, or use angr

**4. angr explore(find=success, avoid=failure) with symbolic stdin** _(module symbolic_analysis, outcome: skipped)_
- Discovered: success branch refs ['0x1309'], failure refs ['0x11b2', '0x131a']
- Why it matters: a single success path guarded by input-dependent branches is the textbook angr case
- Evidence: 8 functions; input via stdin; length from strlen compare: 8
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
| transformations | ok | 0.16 |  |
| constraints | ok |  |  |
| symbolic_analysis | ok |  |  |
| resource_extraction | ok |  |  |
| flag_detection | ok |  |  |

## 11. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t07_linear
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t07_linear
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t07_linear
checksec --output=json --file=/home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t07_linear
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t07_linear
```

## 12. Manual next steps

1. Edit constraints/z3_template.py (or spec_template.yaml) with the equations from the decompiled check, then run it. The tool will not invent equations it did not see.
2. Symbolic execution looks appropriate: review and run /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t07_linear/practice_solvers/angr_solve.py (or re-run with --symbolic).
3. Read main @ 0x1169 (score 45.8: references success message; references failure message; references prompt/password string). Ghidra: press G, enter 0x1169. r2: `s 0x1169; pdf`.
4. Read register_tm_clones @ 0x10e0 (score 0.22: bit shifts/rotations; (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x10e0. r2: `s 0x10e0; pdf`.
5. Read frame_dummy @ 0x1160 (score 0.06: 1 loop(s); (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x1160. r2: `s 0x1160; pdf`.
6. No flag candidate yet: reconstruct the check from decompiled/*.c, then encode it as a transformation Pipeline or a Z3 model (see constraints/ templates).
7. Arithmetic-heavy check detected: transcribe equations into constraints/z3_template.py and solve.
8. Ghidra results unavailable – open the binary in the Ghidra GUI or run with --deep.
9. [linear-equations] Transcribe each equation from the decompiled check (keep integer widths)
10. [linear-equations] Solve with Z3 (constraints/z3_template.py) or Gaussian elimination

## 13. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
