# Reverse engineering report: `e09_vm`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=f6116da6df3932bf9ce8be58952597dea8611ebd, for GNU/Linux 3.2.0, not stripped |
| Format | elf |
| Size | 16088 |
| SHA-256 | 91953eb810912ccde57c2aff81ca15a2926ecaecc7d69ca48333b77a91b7490f |
| MD5 | 805bd732f5e03156dc91e190c6e14bbc |
| Architecture | x86_64 64-bit little |
| Entry point | 0x11c0 |
| main() | 0x1070 |
| Language/compiler | c / GCC: (Debian 15.3.0-2) 15.3.0 |
| Stripped | False |
| Static | False |
| Entropy | 1.8953 |
| Suspected category | advanced |
| Analysis time | 6.65 s (standard mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| low | unverified | `kj{ljej}` | referenced@0x200e | transformation search | 0x200e / 0x200e | xor 0x0f + reverse |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Custom VM / bytecode interpreter | advanced | 5.0 | medium | signal vm_dispatch=True; hypothesis vm-interpreter |

## 4. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `main` | 0x1070 | 29.0 | reads input: __isoc23_scanf; 1 byte-vs-constant compares (char-by-char check); 8 loop(s); dispatch-loop shape (switch inside loop) - possible VM |
| 2 | `register_tm_clones` | 0x1220 | 0.22 | bit shifts/rotations; (down-weighted: runtime/CRT name) |
| 3 | `frame_dummy` | 0x12a0 | 0.06 | 1 loop(s); (down-weighted: runtime/CRT name) |

Decompiled output: 3 file(s) in `decompiled/` – e.g. `frame_dummy_001012a0.c`, `main_00101070.c`, `register_tm_clones_00101220.c`

## 5. Interesting strings


## 6. Relevant constants (with origin)

- `.rodata+0x0` (bytes, 228 bytes, VA 0x2000): `01000200766d3e2000253739730072656a656374656400616363657074656400…`
- `.rodata+0x100` (bytes, 265 bytes, VA 0x2100): `11000022000310014730000111000122000a1001593000011100022200111001…`
- `referenced@0x2100` (bytes, 415 bytes, VA 0x2100): `11000022000310014730000111000122000a1001593000011100022200111001…`
- `referenced@0x2020` (bytes, 224 bytes, VA 0x2020): `6df1ffff8df0ffffe0f0ffffe0f0ffffe0f0ffffe0f0ffffe0f0ffffe0f0ffff…`
- `referenced@0x2020` (bytes, 196 bytes, VA 0x2020): `6df1ffff8df0ffffe0f0ffffe0f0ffffe0f0ffffe0f0ffffe0f0ffffe0f0ffff…`
- `referenced@0x2004` (bytes, 5 bytes, VA 0x2004): `766d3e2000`
- `referenced@0x2004` (bytes, 224 bytes, VA 0x2004): `766d3e2000253739730072656a6563746564006163636570746564006df1ffff…`
- `referenced@0x2009` (bytes, 5 bytes, VA 0x2009): `2537397300`
- `referenced@0x2009` (bytes, 219 bytes, VA 0x2009): `253739730072656a6563746564006163636570746564006df1ffff8df0ffffe0…`
- `referenced@0x2017` (bytes, 9 bytes, VA 0x2017): `616363657074656400`
- `referenced@0x2017` (bytes, 8 bytes, VA 0x2017): `6163636570746564`
- `referenced@0x2017` (bytes, 205 bytes, VA 0x2017): `6163636570746564006df1ffff8df0ffffe0f0ffffe0f0ffffe0f0ffffe0f0ff…`
- `referenced@0x200e` (bytes, 9 bytes, VA 0x200e): `72656a656374656400`
- `referenced@0x200e` (bytes, 8 bytes, VA 0x200e): `72656a6563746564`
- `referenced@0x200e` (bytes, 214 bytes, VA 0x200e): `72656a6563746564006163636570746564006df1ffff8df0ffffe0f0ffffe0f0…`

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
| .dynsym | 0x3b8 | 0x3b8 | 216 | R-- | 0.618 |
| .dynstr | 0x490 | 0x490 | 174 | R-- | 4.704 |
| .gnu.version | 0x53e | 0x53e | 18 | R-- | 1.233 |
| .gnu.version_r | 0x550 | 0x550 | 64 | R-- | 2.474 |
| .rela.dyn | 0x590 | 0x590 | 192 | R-- | 1.375 |
| .rela.plt | 0x650 | 0x650 | 72 | R-- | 1.013 |
| .init | 0x1000 | 0x1000 | 23 | R-X | 3.915 |
| .plt | 0x1020 | 0x1020 | 64 | R-X | 3.24 |
| .plt.got | 0x1060 | 0x1060 | 8 | R-X | 2.75 |
| .text | 0x1070 | 0x1070 | 569 | R-X | 5.593 |
| .fini | 0x12ac | 0x12ac | 9 | R-X | 2.503 |
| .rodata | 0x2000 | 0x2000 | 521 | R-- | 4.168 |
| .eh_frame_hdr | 0x220c | 0x220c | 44 | R-- | 3.055 |
| .eh_frame | 0x2238 | 0x2238 | 168 | R-- | 3.612 |
| .note.gnu.property | 0x22e0 | 0x22e0 | 32 | R-- | 2.055 |
| .note.ABI-tag | 0x2300 | 0x2300 | 32 | R-- | 1.561 |
| .init_array | 0x3dd0 | 0x2dd0 | 8 | RW- | 1.061 |
| .fini_array | 0x3dd8 | 0x2dd8 | 8 | RW- | 1.061 |
| .dynamic | 0x3de0 | 0x2de0 | 480 | RW- | 1.445 |
| .got | 0x3fc0 | 0x2fc0 | 40 | RW- | -0.0 |
| .got.plt | 0x3fe8 | 0x2fe8 | 48 | RW- | 1.051 |
| .data | 0x4018 | 0x3018 | 16 | RW- | 0.669 |
| .bss | 0x4028 | 0x3028 | 8 | RW- | 0.0 |
| .comment | 0x0 | 0x3028 | 30 | --- | 4.148 |
| .symtab | 0x0 | 0x3048 | 936 | --- | 1.771 |
| .strtab | 0x0 | 0x33f0 | 526 | --- | 4.92 |
| .shstrtab | 0x0 | 0x35fe | 282 | --- | 4.263 |

## 8. Hypotheses

- **vm-interpreter** (medium): Custom virtual machine / bytecode interpreter suspected
  - evidence: main: dispatch on al with 4 opcode values, 1 jump table(s), 8 loop(s)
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

**2. Ghidra headless auto-analysis + decompile main and top-ranked functions** _(module ghidra, outcome: ok)_
- Discovered: native x86_64 code, 8 functions, top candidates ['main', 'register_tm_clones', 'frame_dummy']
- Why it matters: pseudocode of the candidate functions is the fastest way to reconstruct the validation algorithm
- Evidence: main score=29.0; register_tm_clones score=0.22; frame_dummy score=0.06; _init score=0.0
- Expected: decompiled/*.c for prioritised functions, string xrefs, imports
- If it fails: r2 pdf / capstone disassembly in disassembly/; open the GUI manually

**3. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets** _(module transformations, outcome: pending)_
- Discovered: 2 candidate byte arrays/constants in data sections
- Why it matters: encoded flags are usually stored as a byte array that the check transforms (xor/add/rol/base64) before comparing
- Evidence: .rodata+0x0 len=228 H=2.72; .rodata+0x100 len=265 H=3.97
- Expected: decoded flag candidates with exact transform chain
- If it fails: reconstruct the transform from decompiled code and use the Pipeline API / Z3

**4. Z3 bit-vector model (template generated for review)** _(module constraints, outcome: pending)_
- Discovered: arithmetic/bitwise-heavy validation (xor_loop)
- Why it matters: when each input byte is mixed with others, a constraint solver recovers the input faster than manual inversion
- Evidence: main: mul/div=0 xor=1 cmp=5; register_tm_clones: mul/div=0 xor=0 cmp=1; frame_dummy: mul/div=0 xor=0 cmp=0
- Expected: a model that satisfies all transcribed constraints
- If it fails: check sign/overflow semantics (use wider bit-vectors), split constraints, or use angr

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
| radare2 | ok | 0.02 | 12 functions |
| ghidra | ok | 5.24 |  |
| transformations | ok | 1.26 |  |
| vm_analysis | ok |  |  |
| constraints | ok |  |  |
| symbolic_analysis | ok |  |  |
| resource_extraction | ok |  |  |
| flag_detection | ok |  |  |

**Backend comparison / disagreements:**

- Ghidra image base offset 0x100000 (PIE): Ghidra address = file address + 0x100000
- function count: capstone=8 ghidra=21 (common 8)
- 5 functions found only by Ghidra (unreached by direct calls - indirect calls, tail calls or jump tables): 0x1020, 0x1030, 0x1040, 0x1050, 0x1060
- top functions - ghidra: main(13), _init(0), FUN_00101020(0), puts(0), printf(0) | capstone: main(29.0), register_tm_clones(0.22), frame_dummy(0.06), _init(0.0), _start(0.0)
- function count: capstone=8 r2=12 common=8

## 11. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e09_vm
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e09_vm
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e09_vm
checksec --output=json --file=/home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e09_vm
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e09_vm
/usr/share/ghidra/support/analyzeHeadless /tmp/revtk_ghidra_8zh3sr_6 revtk -import /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e09_vm -overwrite -scriptPath /home/gautam/THM/AI/rev-toolkit/ghidra_scripts -postScript ExportAnalysis.java /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e09_vm/ghidra 25 0x101070,0x101070,0x101220,0x1012a0 30 -deleteProject -analysisTimeoutPerFile 119 -max-cpu 4
r2 -2 -q -e log.level=0 -c 'e scr.color=0; e bin.relocs.apply=true; aaa; ij; aflj; izj; iij; iEj; iSj' /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e09_vm
```

## 12. Manual next steps

1. Edit constraints/z3_template.py (or spec_template.yaml) with the equations from the decompiled check, then run it. The tool will not invent equations it did not see.
2. Read main @ 0x1070 (score 29.0: reads input: __isoc23_scanf; 1 byte-vs-constant compares (char-by-char check); 8 loop(s)). Ghidra: press G, enter 0x1070. r2: `s 0x1070; pdf`.
3. Read register_tm_clones @ 0x1220 (score 0.22: bit shifts/rotations; (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x1220. r2: `s 0x1220; pdf`.
4. Read frame_dummy @ 0x12a0 (score 0.06: 1 loop(s); (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x12a0. r2: `s 0x12a0; pdf`.
5. [vm-interpreter] Identify the VM state: instruction pointer, registers/stack array, bytecode pointer
6. [vm-interpreter] Map each case/handler to semantics; fill practice_solvers/isa_template_*.yaml
7. [vm-interpreter] Find fetch-decode-execute loop; map opcodes to handlers
8. [vm-interpreter] Write a disassembler (ISA YAML), then emulate or translate to Z3

## 13. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
