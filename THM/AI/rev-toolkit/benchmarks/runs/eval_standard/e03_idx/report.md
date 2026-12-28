# Reverse engineering report: `e03_idx`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=1ffa10103fc6d692f3e738ac61bdc402cf2577f9, for GNU/Linux 3.2.0, not stripped |
| Format | elf |
| Size | 16144 |
| SHA-256 | d2d60c7dd66332e68b5ae3766e453ad9e950f35838e55907c9da4d35d5d66c8f |
| MD5 | 64079d034e5e9e3d872040ef58b9b6eb |
| Architecture | x86_64 64-bit little |
| Entry point | 0x1080 |
| main() | 0x1169 |
| Language/compiler | c / GCC: (Debian 15.3.0-2) 15.3.0 |
| Stripped | False |
| Static | False |
| Entropy | 1.655 |
| Suspected category | encoding |
| Analysis time | 5.53 s (standard mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| high | format-match | `CUSTOM{p0s1t10n_d3p3nd3nt}` | referenced@0x2010 | transformation search | 0x2010 / 0x2010 | xor index (i*1+0x20) |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Position-dependent transformation (i-based xor/add) | encoding | 5.0 | medium | signal transform_index=True; signal xor_loop=True |

## 4. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `main` | 0x1169 | 17.5 | reads input: __isoc23_scanf; checks length (strlen); 1 loop(s); is main() |
| 2 | `register_tm_clones` | 0x10e0 | 0.22 | bit shifts/rotations; (down-weighted: runtime/CRT name) |
| 3 | `frame_dummy` | 0x1160 | 0.06 | 1 loop(s); (down-weighted: runtime/CRT name) |

Decompiled output: 3 file(s) in `decompiled/` – e.g. `frame_dummy_00101160.c`, `main_00101169.c`, `register_tm_clones_001010e0.c`

## 5. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x2027 | 0x2027 | .rodata | `YLDpassword? ` | main |
| 0x203a | 0x203a | .rodata | `denied` | main |
| 0x2041 | 0x2041 | .rodata | `granted` | main |

## 6. Relevant constants (with origin)

- `.rodata+0x10` (bytes, 56 bytes, VA 0x2010): `637471776b685d57185a1b5f1d1d4070540242005a5105594c4470617373776f…`
- `stack-array@0x11c8` (stack-bytes, 8 bytes, VA 0x11c8): `0000000000000000`
- `referenced@0x2027` (bytes, 14 bytes, VA 0x2027): `594c4470617373776f72643f2000`
- `referenced@0x2027` (bytes, 52 bytes, VA 0x2027): `594c4470617373776f72643f2000253739730064656e696564006772616e7465…`
- `referenced@0x2027` (bytes, 13 bytes, VA 0x2027): `594c4470617373776f72643f20`
- `referenced@0x2027` (bytes, 33 bytes, VA 0x2027): `594c4470617373776f72643f2000253739730064656e696564006772616e7465…`
- `referenced@0x2027` (bytes, 26 bytes, VA 0x2027): `594c4470617373776f72643f2000253739730064656e69656400`
- `referenced@0x2027` (bytes, 104 bytes, VA 0x2027): `594c4470617373776f72643f2000253739730064656e696564006772616e7465…`
- `referenced@0x2035` (bytes, 5 bytes, VA 0x2035): `2537397300`
- `referenced@0x2035` (bytes, 52 bytes, VA 0x2035): `253739730064656e696564006772616e74656400000000011b033b2800000004…`
- `referenced@0x2035` (bytes, 19 bytes, VA 0x2035): `253739730064656e696564006772616e746564`
- `referenced@0x2035` (bytes, 26 bytes, VA 0x2035): `253739730064656e696564006772616e74656400000000011b03`
- `referenced@0x2035` (bytes, 104 bytes, VA 0x2035): `253739730064656e696564006772616e74656400000000011b033b2800000004…`
- `referenced@0x203a` (bytes, 7 bytes, VA 0x203a): `64656e69656400`
- `referenced@0x203a` (bytes, 52 bytes, VA 0x203a): `64656e696564006772616e74656400000000011b033b2800000004000000d4ef…`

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
| .text | 0x1080 | 0x1080 | 440 | R-X | 5.311 |
| .fini | 0x1238 | 0x1238 | 9 | R-X | 2.503 |
| .rodata | 0x2000 | 0x2000 | 73 | R-- | 4.598 |
| .eh_frame_hdr | 0x204c | 0x204c | 44 | R-- | 3.163 |
| .eh_frame | 0x2078 | 0x2078 | 172 | R-- | 3.628 |
| .note.gnu.property | 0x2128 | 0x2128 | 32 | R-- | 2.055 |
| .note.ABI-tag | 0x2148 | 0x2148 | 32 | R-- | 1.561 |
| .init_array | 0x3dd0 | 0x2dd0 | 8 | RW- | 1.061 |
| .fini_array | 0x3dd8 | 0x2dd8 | 8 | RW- | 1.061 |
| .dynamic | 0x3de0 | 0x2de0 | 480 | RW- | 1.456 |
| .got | 0x3fc0 | 0x2fc0 | 40 | RW- | -0.0 |
| .got.plt | 0x3fe8 | 0x2fe8 | 56 | RW- | 1.127 |
| .data | 0x4020 | 0x3020 | 16 | RW- | 0.669 |
| .bss | 0x4030 | 0x3030 | 8 | RW- | 0.0 |
| .comment | 0x0 | 0x3030 | 30 | --- | 4.148 |
| .symtab | 0x0 | 0x3050 | 960 | --- | 1.736 |
| .strtab | 0x0 | 0x3410 | 545 | --- | 4.914 |
| .shstrtab | 0x0 | 0x3631 | 282 | --- | 4.263 |

## 8. Hypotheses

- **position-dependent** (medium): Position-dependent transformation (i-based xor/add)
  - evidence: signal transform_index=True
  - evidence: signal xor_loop=True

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
- Evidence: main score=17.5; register_tm_clones score=0.22; frame_dummy score=0.06; _init score=0.0
- Expected: decompiled/*.c for prioritised functions, string xrefs, imports
- If it fails: r2 pdf / capstone disassembly in disassembly/; open the GUI manually

**3. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets** _(module transformations, outcome: pending)_
- Discovered: 2 candidate byte arrays/constants in data sections
- Why it matters: encoded flags are usually stored as a byte array that the check transforms (xor/add/rol/base64) before comparing
- Evidence: .rodata+0x10 len=56 H=5.07; stack-array@0x11c8 len=8 H=None
- Expected: decoded flag candidates with exact transform chain
- If it fails: reconstruct the transform from decompiled code and use the Pipeline API / Z3

**4. Z3 bit-vector model (template generated for review)** _(module constraints, outcome: pending)_
- Discovered: arithmetic/bitwise-heavy validation (xor_loop)
- Why it matters: when each input byte is mixed with others, a constraint solver recovers the input faster than manual inversion
- Evidence: main: mul/div=0 xor=1 cmp=3; register_tm_clones: mul/div=0 xor=0 cmp=1; frame_dummy: mul/div=0 xor=0 cmp=0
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
| radare2 | ok | 0.02 | 13 functions |
| ghidra | ok | 4.89 |  |
| transformations | ok | 0.49 |  |
| constraints | ok |  |  |
| symbolic_analysis | ok |  |  |
| resource_extraction | ok |  |  |
| flag_detection | ok |  |  |

**Backend comparison / disagreements:**

- Ghidra image base offset 0x100000 (PIE): Ghidra address = file address + 0x100000
- function count: capstone=8 ghidra=23 (common 8)
- 6 functions found only by Ghidra (unreached by direct calls - indirect calls, tail calls or jump tables): 0x1020, 0x1030, 0x1040, 0x1050, 0x1060, 0x1070
- top functions - ghidra: main(45), _init(0), FUN_00101020(0), puts(0), strlen(0) | capstone: main(17.5), register_tm_clones(0.22), frame_dummy(0.06), _init(0.0), _start(0.0)
- function count: capstone=8 r2=13 common=8

## 11. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e03_idx
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e03_idx
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e03_idx
checksec --output=json --file=/home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e03_idx
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e03_idx
/usr/share/ghidra/support/analyzeHeadless /tmp/revtk_ghidra__an97wyl revtk -import /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e03_idx -overwrite -scriptPath /home/gautam/THM/AI/rev-toolkit/ghidra_scripts -postScript ExportAnalysis.java /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e03_idx/ghidra 25 0x101169,0x101169,0x1010e0,0x101160 30 -deleteProject -analysisTimeoutPerFile 119 -max-cpu 4
r2 -2 -q -e log.level=0 -c 'e scr.color=0; e bin.relocs.apply=true; aaa; ij; aflj; izj; iij; iEj; iSj' /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e03_idx
```

## 12. Manual next steps

1. Edit constraints/z3_template.py (or spec_template.yaml) with the equations from the decompiled check, then run it. The tool will not invent equations it did not see.
2. Read main @ 0x1169 (score 17.5: reads input: __isoc23_scanf; checks length (strlen); 1 loop(s)). Ghidra: press G, enter 0x1169. r2: `s 0x1169; pdf`.
3. Read register_tm_clones @ 0x10e0 (score 0.22: bit shifts/rotations; (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x10e0. r2: `s 0x10e0; pdf`.
4. Read frame_dummy @ 0x1160 (score 0.06: 1 loop(s); (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x1160. r2: `s 0x1160; pdf`.
5. [position-dependent] Look for the loop counter used as an operand: buf[i] ^ i, buf[i] + i*K

## 13. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
