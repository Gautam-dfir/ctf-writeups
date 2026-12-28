# Reverse engineering report: `carved_00003e50.gzip`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=1ddc5435cc4343cf9e0fea5a15b3a5c61304ec62, for GNU/Linux 3.2.0, not stripped |
| Format | elf |
| Size | 16144 |
| SHA-256 | c8a4c4bda56c6c55bc0d320c19b5773594b86d9eb6c4e378b66104142e7ff3ef |
| MD5 | 18b96e6479f23d708a40ac21862fb8a5 |
| Architecture | x86_64 64-bit little |
| Entry point | 0x1080 |
| main() | 0x1169 |
| Language/compiler | c / GCC: (Debian 15.3.0-2) 15.3.0 |
| Stripped | False |
| Static | False |
| Entropy | 1.6458 |
| Suspected category | encoding |
| Analysis time | 10.35 s (standard mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| medium | unverified | `flag{n3st3d_st4g3_tw0}` | referenced@0x2010 | transformation search | 0x2010 / 0x2010 | xor 0x42 |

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

Decompiled output: 3 file(s) in `decompiled/` – e.g. `frame_dummy_00101160.c`, `main_00101169.c`, `register_tm_clones_001010e0.c`

## 5. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x2022 | 0x2022 | .rodata | `65r?flag> ` | main |
| 0x2032 | 0x2032 | .rodata | `Nope` | main |
| 0x2037 | 0x2037 | .rodata | `Correct!` | main |

## 6. Relevant constants (with origin)

- `.rodata+0x10` (bytes, 47 bytes, VA 0x2010): `242e2325392c71313671261d31367625711d3635723f666c61673e2000253633…`
- `stack-array@0x11c8` (stack-bytes, 8 bytes, VA 0x11c8): `0000000000000000`
- `referenced@0x2022` (bytes, 11 bytes, VA 0x2022): `3635723f666c61673e2000`
- `referenced@0x2022` (bytes, 44 bytes, VA 0x2022): `3635723f666c61673e200025363373004e6f706500436f72726563742100011b…`
- `referenced@0x2022` (bytes, 10 bytes, VA 0x2022): `3635723f666c61673e20`
- `referenced@0x2022` (bytes, 35 bytes, VA 0x2022): `3635723f666c61673e200025363373004e6f706500436f72726563742100011b…`
- `referenced@0x2022` (bytes, 22 bytes, VA 0x2022): `3635723f666c61673e200025363373004e6f70650043`
- `referenced@0x2022` (bytes, 88 bytes, VA 0x2022): `3635723f666c61673e200025363373004e6f706500436f72726563742100011b…`
- `referenced@0x202d` (bytes, 5 bytes, VA 0x202d): `2536337300`
- `referenced@0x202d` (bytes, 44 bytes, VA 0x202d): `25363373004e6f706500436f72726563742100011b033b2c00000004000000e0…`
- `referenced@0x202d` (bytes, 24 bytes, VA 0x202d): `25363373004e6f706500436f72726563742100011b033b2c`
- `referenced@0x202d` (bytes, 22 bytes, VA 0x202d): `25363373004e6f706500436f72726563742100011b03`
- `referenced@0x202d` (bytes, 88 bytes, VA 0x202d): `25363373004e6f706500436f72726563742100011b033b2c00000004000000e0…`
- `referenced@0x2032` (bytes, 5 bytes, VA 0x2032): `4e6f706500`
- `referenced@0x2032` (bytes, 44 bytes, VA 0x2032): `4e6f706500436f72726563742100011b033b2c00000004000000e0efffff7800…`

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
| .text | 0x1080 | 0x1080 | 434 | R-X | 5.268 |
| .fini | 0x1234 | 0x1234 | 9 | R-X | 2.503 |
| .rodata | 0x2000 | 0x2000 | 64 | R-- | 4.354 |
| .eh_frame_hdr | 0x2040 | 0x2040 | 44 | R-- | 3.163 |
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
| .symtab | 0x0 | 0x3050 | 960 | --- | 1.736 |
| .strtab | 0x0 | 0x3410 | 544 | --- | 4.903 |
| .shstrtab | 0x0 | 0x3630 | 282 | --- | 4.263 |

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

**2. Ghidra headless auto-analysis + decompile main and top-ranked functions** _(module ghidra, outcome: ok)_
- Discovered: native x86_64 code, 8 functions, top candidates ['main', 'register_tm_clones', 'frame_dummy']
- Why it matters: pseudocode of the candidate functions is the fastest way to reconstruct the validation algorithm
- Evidence: main score=35.5; register_tm_clones score=0.22; frame_dummy score=0.06; _init score=0.0
- Expected: decompiled/*.c for prioritised functions, string xrefs, imports
- If it fails: r2 pdf / capstone disassembly in disassembly/; open the GUI manually

**3. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets** _(module transformations, outcome: pending)_
- Discovered: 2 candidate byte arrays/constants in data sections
- Why it matters: encoded flags are usually stored as a byte array that the check transforms (xor/add/rol/base64) before comparing
- Evidence: .rodata+0x10 len=47 H=4.81; stack-array@0x11c8 len=8 H=None
- Expected: decoded flag candidates with exact transform chain
- If it fails: reconstruct the transform from decompiled code and use the Pipeline API / Z3

**4. Z3 bit-vector model (template generated for review)** _(module constraints, outcome: pending)_
- Discovered: arithmetic/bitwise-heavy validation (xor_loop)
- Why it matters: when each input byte is mixed with others, a constraint solver recovers the input faster than manual inversion
- Evidence: main: mul/div=0 xor=1 cmp=3; register_tm_clones: mul/div=0 xor=0 cmp=1; frame_dummy: mul/div=0 xor=0 cmp=0
- Expected: a model that satisfies all transcribed constraints
- If it fails: check sign/overflow semantics (use wider bit-vectors), split constraints, or use angr

**5. angr explore(find=success, avoid=failure) with symbolic stdin** _(module symbolic_analysis, outcome: skipped)_
- Discovered: success branch refs ['0x121c'], failure refs ['0x11b2', '0x11fa']
- Why it matters: a single success path guarded by input-dependent branches is the textbook angr case
- Evidence: 8 functions; input via stdin; length from strlen compare: 22
- Expected: concrete input that reaches the success message
- If it fails: path explosion/unsupported calls -> hook functions, constrain length/charset, or use Z3 on the transcribed check

## 10. Module status

| Module | State | Time (s) | Note |
|---|---|---|---|
| identification | ok | 0.01 |  |
| elf_analysis | ok | 0.06 |  |
| packing_detection | ok |  |  |
| strings | ok |  |  |
| decode_strings | ok |  |  |
| data_blobs | ok |  |  |
| stack_strings | ok |  |  |
| static_capstone | ok |  |  |
| radare2 | ok | 0.02 | 13 functions |
| ghidra | ok | 4.74 |  |
| transformations | ok | 0.44 |  |
| constraints | ok |  |  |
| symbolic_analysis | ok |  |  |
| resource_extraction | ok |  |  |
| flag_detection | ok |  |  |

**Backend comparison / disagreements:**

- Ghidra image base offset 0x100000 (PIE): Ghidra address = file address + 0x100000
- function count: capstone=8 ghidra=23 (common 8)
- 6 functions found only by Ghidra (unreached by direct calls - indirect calls, tail calls or jump tables): 0x1020, 0x1030, 0x1040, 0x1050, 0x1060, 0x1070
- top functions - ghidra: main(53), _init(0), FUN_00101020(0), puts(0), strlen(0) | capstone: main(35.5), register_tm_clones(0.22), frame_dummy(0.06), _init(0.0), _start(0.0)
- function count: capstone=8 r2=13 common=8

## 11. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e10_embedded/extracted_resources/carved_00003e50.gzip
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e10_embedded/extracted_resources/carved_00003e50.gzip
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e10_embedded/extracted_resources/carved_00003e50.gzip
checksec --output=json --file=/home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e10_embedded/extracted_resources/carved_00003e50.gzip
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e10_embedded/extracted_resources/carved_00003e50.gzip
/usr/share/ghidra/support/analyzeHeadless /tmp/revtk_ghidra_9yuz_1it revtk -import /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e10_embedded/extracted_resources/carved_00003e50.gzip -overwrite -scriptPath /home/gautam/THM/AI/rev-toolkit/ghidra_scripts -postScript ExportAnalysis.java /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e10_embedded/children/carved_00003e50.gzip/ghidra 25 0x101169,0x101169,0x1010e0,0x101160 30 -deleteProject -analysisTimeoutPerFile 114 -max-cpu 4
r2 -2 -q -e log.level=0 -c 'e scr.color=0; e bin.relocs.apply=true; aaa; ij; aflj; izj; iij; iEj; iSj' /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e10_embedded/extracted_resources/carved_00003e50.gzip
```

## 12. Manual next steps

1. Edit constraints/z3_template.py (or spec_template.yaml) with the equations from the decompiled check, then run it. The tool will not invent equations it did not see.
2. Symbolic execution looks appropriate: review and run /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e10_embedded/children/carved_00003e50.gzip/practice_solvers/angr_solve.py (or re-run with --symbolic).
3. Read main @ 0x1169 (score 35.5: references success message; references flag-like string; reads input: __isoc23_scanf). Ghidra: press G, enter 0x1169. r2: `s 0x1169; pdf`.
4. Read register_tm_clones @ 0x10e0 (score 0.22: bit shifts/rotations; (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x10e0. r2: `s 0x10e0; pdf`.
5. Read frame_dummy @ 0x1160 (score 0.06: 1 loop(s); (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x1160. r2: `s 0x1160; pdf`.
6. [xor-single] Find the key (immediate in the loop, or derive from known prefix 'flag{' ^ ciphertext)
7. [xor-single] Check key length by looking for i % N in the loop

## 13. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
