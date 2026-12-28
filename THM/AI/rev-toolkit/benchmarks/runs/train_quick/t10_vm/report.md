# Reverse engineering report: `t10_vm`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=e61d4e9917888b2858fcc6c01c0441c23f9c5bca, for GNU/Linux 3.2.0, not stripped |
| Format | elf |
| Size | 16088 |
| SHA-256 | 0c6a8c0a64e7a2d8a9ce786523d04884dd75304b1642fde7b79a3bbf799a7491 |
| MD5 | 4bde00aefc7f4e264747656c99c0209c |
| Architecture | x86_64 64-bit little |
| Entry point | 0x1070 |
| main() | 0x1159 |
| Language/compiler | c / GCC: (Debian 15.3.0-2) 15.3.0 |
| Stripped | False |
| Static | False |
| Entropy | 1.838 |
| Suspected category | advanced |
| Analysis time | 0.38 s (quick mode) |

## 2. Flag candidates

No flag candidates found automatically. See *Manual next steps*.

## 3. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Custom VM / bytecode interpreter | advanced | 5.0 | medium | signal vm_dispatch=True; hypothesis vm-interpreter |

## 4. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `main` | 0x1159 | 35.5 | references success message; references prompt/password string; reads input: __isoc23_scanf; 1 loop(s) |
| 2 | `register_tm_clones` | 0x10d0 | 0.22 | bit shifts/rotations; (down-weighted: runtime/CRT name) |
| 3 | `frame_dummy` | 0x1150 | 0.06 | 1 loop(s); (down-weighted: runtime/CRT name) |

## 5. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x20a5 | 0x20a5 | .rodata | `Wrong` | main |
| 0x20ab | 0x20ab | .rodata | `Correct!` | main |

## 6. Relevant constants (with origin)

- `.rodata+0x20` (bytes, 154 bytes, VA 0x2020): `02000133030155040201013303015f0402020133030152040203013303015404…`
- `stack-array@0x1164` (stack-bytes, 8 bytes, VA 0x1164): `0000000000000000`
- `referenced@0x2020` (bytes, 121 bytes, VA 0x2020): `02000133030155040201013303015f0402020133030152040203013303015404…`
- `referenced@0x2099` (bytes, 7 bytes, VA 0x2099): `436f64653a2000`
- `referenced@0x2099` (bytes, 6 bytes, VA 0x2099): `436f64653a20`
- `referenced@0x2099` (bytes, 33 bytes, VA 0x2099): `436f64653a2000253633730057726f6e6700436f72726563742100626164206f…`
- `referenced@0x20a0` (bytes, 5 bytes, VA 0x20a0): `2536337300`
- `referenced@0x20a0` (bytes, 26 bytes, VA 0x20a0): `253633730057726f6e6700436f72726563742100626164206f70`
- `referenced@0x20a5` (bytes, 6 bytes, VA 0x20a5): `57726f6e6700`
- `referenced@0x20a5` (bytes, 21 bytes, VA 0x20a5): `57726f6e6700436f72726563742100626164206f70`
- `referenced@0x20ab` (bytes, 9 bytes, VA 0x20ab): `436f72726563742100`
- `referenced@0x20ab` (bytes, 8 bytes, VA 0x20ab): `436f727265637421`
- `referenced@0x20ab` (bytes, 15 bytes, VA 0x20ab): `436f72726563742100626164206f70`
- `referenced@0x20b4` (bytes, 155 bytes, VA 0x20b4): `626164206f700000011b033b280000000400000064efffff74000000a4efffff…`
- `referenced@0x20b4` (bytes, 6 bytes, VA 0x20b4): `626164206f70`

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
| .dynsym | 0x3b8 | 0x3b8 | 216 | R-- | 0.618 |
| .dynstr | 0x490 | 0x490 | 174 | R-- | 4.704 |
| .gnu.version | 0x53e | 0x53e | 18 | R-- | 1.233 |
| .gnu.version_r | 0x550 | 0x550 | 64 | R-- | 2.474 |
| .rela.dyn | 0x590 | 0x590 | 192 | R-- | 1.375 |
| .rela.plt | 0x650 | 0x650 | 72 | R-- | 1.013 |
| .init | 0x1000 | 0x1000 | 23 | R-X | 3.915 |
| .plt | 0x1020 | 0x1020 | 64 | R-X | 3.24 |
| .plt.got | 0x1060 | 0x1060 | 8 | R-X | 2.75 |
| .text | 0x1070 | 0x1070 | 738 | R-X | 5.509 |
| .fini | 0x1354 | 0x1354 | 9 | R-X | 2.503 |
| .rodata | 0x2000 | 0x2000 | 187 | R-- | 4.125 |
| .eh_frame_hdr | 0x20bc | 0x20bc | 44 | R-- | 3.055 |
| .eh_frame | 0x20e8 | 0x20e8 | 172 | R-- | 3.643 |
| .note.gnu.property | 0x2198 | 0x2198 | 32 | R-- | 2.055 |
| .note.ABI-tag | 0x21b8 | 0x21b8 | 32 | R-- | 1.561 |
| .init_array | 0x3dd0 | 0x2dd0 | 8 | RW- | 1.061 |
| .fini_array | 0x3dd8 | 0x2dd8 | 8 | RW- | 1.061 |
| .dynamic | 0x3de0 | 0x2de0 | 480 | RW- | 1.445 |
| .got | 0x3fc0 | 0x2fc0 | 40 | RW- | -0.0 |
| .got.plt | 0x3fe8 | 0x2fe8 | 48 | RW- | 1.051 |
| .data | 0x4018 | 0x3018 | 16 | RW- | 0.669 |
| .bss | 0x4028 | 0x3028 | 8 | RW- | 0.0 |
| .comment | 0x0 | 0x3028 | 30 | --- | 4.148 |
| .symtab | 0x0 | 0x3048 | 936 | --- | 1.78 |
| .strtab | 0x0 | 0x33f0 | 526 | --- | 4.91 |
| .shstrtab | 0x0 | 0x35fe | 282 | --- | 4.263 |

## 8. Hypotheses

- **vm-interpreter** (medium): Custom virtual machine / bytecode interpreter suspected
  - evidence: main: dispatch on eax with 6 opcode values, 0 jump table(s), 1 loop(s)
- **vm-interpreter** (medium): Custom VM / bytecode interpreter
  - evidence: signal vm_dispatch=True
  - evidence: hypothesis vm-interpreter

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
- Evidence: .rodata+0x20 len=154 H=4.32; stack-array@0x1164 len=8 H=None
- Expected: decoded flag candidates with exact transform chain
- If it fails: reconstruct the transform from decompiled code and use the Pipeline API / Z3

**3. Z3 bit-vector model (template generated for review)** _(module constraints, outcome: pending)_
- Discovered: arithmetic/bitwise-heavy validation (xor_loop)
- Why it matters: when each input byte is mixed with others, a constraint solver recovers the input faster than manual inversion
- Evidence: main: mul/div=0 xor=1 cmp=11; register_tm_clones: mul/div=0 xor=0 cmp=1; frame_dummy: mul/div=0 xor=0 cmp=0
- Expected: a model that satisfies all transcribed constraints
- If it fails: check sign/overflow semantics (use wider bit-vectors), split constraints, or use angr

**4. angr explore(find=success, avoid=failure) with symbolic stdin** _(module symbolic_analysis, outcome: skipped)_
- Discovered: success branch refs ['0x131e'], failure refs ['0x1308', '0x1334']
- Why it matters: a single success path guarded by input-dependent branches is the textbook angr case
- Evidence: 8 functions; input via stdin; length unknown (default 40)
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
| transformations | ok | 0.24 |  |
| vm_analysis | ok |  |  |
| constraints | ok |  |  |
| symbolic_analysis | ok |  |  |
| resource_extraction | ok |  |  |
| flag_detection | ok |  |  |

## 11. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t10_vm
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t10_vm
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t10_vm
checksec --output=json --file=/home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t10_vm
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t10_vm
```

## 12. Manual next steps

1. Edit constraints/z3_template.py (or spec_template.yaml) with the equations from the decompiled check, then run it. The tool will not invent equations it did not see.
2. Symbolic execution looks appropriate: review and run /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t10_vm/practice_solvers/angr_solve.py (or re-run with --symbolic).
3. Read main @ 0x1159 (score 35.5: references success message; references prompt/password string; reads input: __isoc23_scanf). Ghidra: press G, enter 0x1159. r2: `s 0x1159; pdf`.
4. Read register_tm_clones @ 0x10d0 (score 0.22: bit shifts/rotations; (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x10d0. r2: `s 0x10d0; pdf`.
5. Read frame_dummy @ 0x1150 (score 0.06: 1 loop(s); (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x1150. r2: `s 0x1150; pdf`.
6. No flag candidate yet: reconstruct the check from decompiled/*.c, then encode it as a transformation Pipeline or a Z3 model (see constraints/ templates).
7. Ghidra results unavailable – open the binary in the Ghidra GUI or run with --deep.
8. [vm-interpreter] Identify the VM state: instruction pointer, registers/stack array, bytecode pointer
9. [vm-interpreter] Map each case/handler to semantics; fill practice_solvers/isa_template_*.yaml
10. [vm-interpreter] Find fetch-decode-execute loop; map opcodes to handlers
11. [vm-interpreter] Write a disassembler (ISA YAML), then emulate or translate to Z3

## 13. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
