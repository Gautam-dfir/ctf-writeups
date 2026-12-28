# Reverse engineering report: `t04_xor_array`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=39d7608ebedf0d78dec23dd51ab42c3757095ce7, for GNU/Linux 3.2.0, not stripped |
| Format | elf |
| Size | 16152 |
| SHA-256 | 4d137689fd8dc1ce8d9f1c74ac4bfef7d02782feb7dc6b41942481925fff80b9 |
| MD5 | f390c3464e17403b14be019d9d262981 |
| Architecture | x86_64 64-bit little |
| Entry point | 0x1080 |
| main() | 0x1169 |
| Language/compiler | c / GCC: (Debian 15.3.0-2) 15.3.0 |
| Stripped | False |
| Static | False |
| Entropy | 1.6517 |
| Suspected category | encoding |
| Analysis time | 0.32 s (quick mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| medium | unverified | `flag{x0r_1s_n0t_crypt0}` | referenced@0x2010 | transformation search | 0x2010 / 0x2010 | xor 0x42 |
| low | unverified | `oehnrq9{V8zVg9}` | referenced@0x2010 | transformation search | 0x2010 / 0x2010 | xor 0x4b |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Single-byte / repeating-key XOR | encoding | 6.0 | high | signal transform_xor=True; signal xor_loop=True |

## 4. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `main` | 0x1169 | 35.5 | references success message; references flag-like string; reads input: __isoc23_scanf; checks length (strlen) |
| 2 | `register_tm_clones` | 0x10e0 | 0.22 | bit shifts/rotations; (down-weighted: runtime/CRT name) |
| 3 | `frame_dummy` | 0x1160 | 0.06 | 1 loop(s); (down-weighted: runtime/CRT name) |

## 5. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x2020 | 0x2020 | .rodata | `!0;26r?flag> ` | main |
| 0x2033 | 0x2033 | .rodata | `Nope` | main |
| 0x2038 | 0x2038 | .rodata | `Correct!` | main |

## 6. Relevant constants (with origin)

- `.rodata+0x10` (bytes, 48 bytes, VA 0x2010): `242e2325393a72301d73311d2c72361d21303b3236723f666c61673e20002536…`
- `stack-array@0x11c8` (stack-bytes, 8 bytes, VA 0x11c8): `0000000000000000`
- `referenced@0x2020` (bytes, 14 bytes, VA 0x2020): `21303b3236723f666c61673e2000`
- `referenced@0x2020` (bytes, 13 bytes, VA 0x2020): `21303b3236723f666c61673e20`
- `referenced@0x2020` (bytes, 32 bytes, VA 0x2020): `21303b3236723f666c61673e200025363373004e6f706500436f727265637421`
- `referenced@0x2020` (bytes, 23 bytes, VA 0x2020): `21303b3236723f666c61673e200025363373004e6f7065`
- `referenced@0x2020` (bytes, 92 bytes, VA 0x2020): `21303b3236723f666c61673e200025363373004e6f706500436f727265637421…`
- `referenced@0x202e` (bytes, 5 bytes, VA 0x202e): `2536337300`
- `referenced@0x202e` (bytes, 18 bytes, VA 0x202e): `25363373004e6f706500436f727265637421`
- `referenced@0x202e` (bytes, 23 bytes, VA 0x202e): `25363373004e6f706500436f7272656374210000000001`
- `referenced@0x202e` (bytes, 92 bytes, VA 0x202e): `25363373004e6f706500436f72726563742100000000011b033b280000000400…`
- `referenced@0x2033` (bytes, 5 bytes, VA 0x2033): `4e6f706500`
- `referenced@0x2033` (bytes, 13 bytes, VA 0x2033): `4e6f706500436f727265637421`
- `referenced@0x2033` (bytes, 23 bytes, VA 0x2033): `4e6f706500436f72726563742100000000011b033b2800`
- `referenced@0x2033` (bytes, 92 bytes, VA 0x2033): `4e6f706500436f72726563742100000000011b033b2800000004000000dcefff…`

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
| .dynsym | 0x3b8 | 0x3b8 | 240 | R-- | 0.629 |
| .dynstr | 0x4a8 | 0x4a8 | 181 | R-- | 4.69 |
| .gnu.version | 0x55e | 0x55e | 20 | R-- | 1.257 |
| .gnu.version_r | 0x578 | 0x578 | 64 | R-- | 2.474 |
| .rela.dyn | 0x5b8 | 0x5b8 | 192 | R-- | 1.395 |
| .rela.plt | 0x678 | 0x678 | 96 | R-- | 1.069 |
| .init | 0x1000 | 0x1000 | 23 | R-X | 3.915 |
| .plt | 0x1020 | 0x1020 | 80 | R-X | 3.292 |
| .plt.got | 0x1070 | 0x1070 | 8 | R-X | 2.75 |
| .text | 0x1080 | 0x1080 | 434 | R-X | 5.285 |
| .fini | 0x1234 | 0x1234 | 9 | R-X | 2.503 |
| .rodata | 0x2000 | 0x2000 | 65 | R-- | 4.358 |
| .eh_frame_hdr | 0x2044 | 0x2044 | 44 | R-- | 3.163 |
| .eh_frame | 0x2070 | 0x2070 | 172 | R-- | 3.628 |
| .note.gnu.property | 0x2120 | 0x2120 | 32 | R-- | 2.055 |
| .note.ABI-tag | 0x2140 | 0x2140 | 32 | R-- | 1.561 |
| .init_array | 0x3dd0 | 0x2dd0 | 8 | RW- | 1.061 |
| .fini_array | 0x3dd8 | 0x2dd8 | 8 | RW- | 1.061 |
| .dynamic | 0x3de0 | 0x2de0 | 480 | RW- | 1.456 |
| .got | 0x3fc0 | 0x2fc0 | 40 | RW- | -0.0 |
| .got.plt | 0x3fe8 | 0x2fe8 | 56 | RW- | 1.127 |
| .data | 0x4020 | 0x3020 | 16 | RW- | 0.669 |
| .bss | 0x4030 | 0x3030 | 8 | RW- | 0.0 |
| .comment | 0x0 | 0x3030 | 30 | --- | 4.148 |
| .symtab | 0x0 | 0x3050 | 960 | --- | 1.748 |
| .strtab | 0x0 | 0x3410 | 551 | --- | 4.91 |
| .shstrtab | 0x0 | 0x3637 | 282 | --- | 4.263 |

## 8. Hypotheses

- **xor-single** (high): Single-byte / repeating-key XOR
  - evidence: signal transform_xor=True
  - evidence: signal xor_loop=True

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
- Evidence: .rodata+0x10 len=48 H=4.8; stack-array@0x11c8 len=8 H=None
- Expected: decoded flag candidates with exact transform chain
- If it fails: reconstruct the transform from decompiled code and use the Pipeline API / Z3

**3. Z3 bit-vector model (template generated for review)** _(module constraints, outcome: pending)_
- Discovered: arithmetic/bitwise-heavy validation (xor_loop)
- Why it matters: when each input byte is mixed with others, a constraint solver recovers the input faster than manual inversion
- Evidence: main: mul/div=0 xor=1 cmp=3; register_tm_clones: mul/div=0 xor=0 cmp=1; frame_dummy: mul/div=0 xor=0 cmp=0
- Expected: a model that satisfies all transcribed constraints
- If it fails: check sign/overflow semantics (use wider bit-vectors), split constraints, or use angr

**4. angr explore(find=success, avoid=failure) with symbolic stdin** _(module symbolic_analysis, outcome: skipped)_
- Discovered: success branch refs ['0x121c'], failure refs ['0x11b2', '0x11fa']
- Why it matters: a single success path guarded by input-dependent branches is the textbook angr case
- Evidence: 8 functions; input via stdin; length from strlen compare: 23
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
| transformations | ok | 0.18 |  |
| constraints | ok |  |  |
| symbolic_analysis | ok |  |  |
| resource_extraction | ok |  |  |
| flag_detection | ok |  |  |

## 11. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t04_xor_array
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t04_xor_array
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t04_xor_array
checksec --output=json --file=/home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t04_xor_array
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t04_xor_array
```

## 12. Manual next steps

1. Edit constraints/z3_template.py (or spec_template.yaml) with the equations from the decompiled check, then run it. The tool will not invent equations it did not see.
2. Symbolic execution looks appropriate: review and run /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t04_xor_array/practice_solvers/angr_solve.py (or re-run with --symbolic).
3. Read main @ 0x1169 (score 35.5: references success message; references flag-like string; reads input: __isoc23_scanf). Ghidra: press G, enter 0x1169. r2: `s 0x1169; pdf`.
4. Read register_tm_clones @ 0x10e0 (score 0.22: bit shifts/rotations; (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x10e0. r2: `s 0x10e0; pdf`.
5. Read frame_dummy @ 0x1160 (score 0.06: 1 loop(s); (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x1160. r2: `s 0x1160; pdf`.
6. Ghidra results unavailable – open the binary in the Ghidra GUI or run with --deep.
7. [xor-single] Find the key (immediate in the loop, or derive from known prefix 'flag{' ^ ciphertext)
8. [xor-single] Check key length by looking for i % N in the loop

## 13. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
