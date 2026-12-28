# Reverse engineering report: `e05_multilayer`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=8c7bf46cb0c4d1f264003918e9b8d1e59ad9fdf1, for GNU/Linux 3.2.0, not stripped |
| Format | elf |
| Size | 16152 |
| SHA-256 | f3de40c2057ec21532293c56942fab8a5ba513b6389c770c36b50e5f42518b15 |
| MD5 | 81bc963480c0eec68d7ece47c93ec35f |
| Architecture | x86_64 64-bit little |
| Entry point | 0x1080 |
| main() | 0x1169 |
| Language/compiler | c / GCC: (Debian 15.3.0-2) 15.3.0 |
| Stripped | False |
| Static | False |
| Entropy | 1.6552 |
| Suspected category | encoding |
| Analysis time | 5.38 s (standard mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| medium | unverified | `CTF7{l4y3r3d_r3v3rs3}` | referenced@0x2010 | transformation search | 0x2010 / 0x2010 | xor 0x5c + reverse |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Single-byte / repeating-key XOR | encoding | 6.0 | high | signal transform_xor=True; signal xor_loop=True |
| Reversed string | basic | 3.0 | medium | signal reversed_flag=True |

## 4. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `main` | 0x1169 | 22.5 | references prompt/password string; reads input: __isoc23_scanf; checks length (strlen); 1 loop(s) |
| 2 | `register_tm_clones` | 0x10e0 | 0.22 | bit shifts/rotations; (down-weighted: runtime/CRT name) |
| 3 | `frame_dummy` | 0x1160 | 0.06 | 1 loop(s); (down-weighted: runtime/CRT name) |

Decompiled output: 3 file(s) in `decompiled/` – e.g. `frame_dummy_00101160.c`, `main_00101169.c`, `register_tm_clones_001010e0.c`

## 5. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x2025 | 0x2025 | .rodata | `Input: ` | main |
| 0x2032 | 0x2032 | .rodata | `Fail` | main |
| 0x2037 | 0x2037 | .rodata | `Success` | main |

## 6. Relevant constants (with origin)

- `.rodata+0x10` (bytes, 46 bytes, VA 0x2010): `216f2f2e6f2a6f2e03386f2e6f256830276b1a081f496e7075743a2000253739…`
- `stack-array@0x11cd` (stack-bytes, 8 bytes, VA 0x11cd): `0000000000000000`
- `referenced@0x2025` (bytes, 8 bytes, VA 0x2025): `496e7075743a2000`
- `referenced@0x2025` (bytes, 28 bytes, VA 0x2025): `496e7075743a200025373973004661696c0053756363657373000001`
- `referenced@0x2025` (bytes, 7 bytes, VA 0x2025): `496e7075743a20`
- `referenced@0x2025` (bytes, 25 bytes, VA 0x2025): `496e7075743a200025373973004661696c0053756363657373`
- `referenced@0x2025` (bytes, 21 bytes, VA 0x2025): `496e7075743a200025373973004661696c00537563`
- `referenced@0x2025` (bytes, 84 bytes, VA 0x2025): `496e7075743a200025373973004661696c00537563636573730000011b033b2c…`
- `referenced@0x202d` (bytes, 5 bytes, VA 0x202d): `2537397300`
- `referenced@0x202d` (bytes, 28 bytes, VA 0x202d): `25373973004661696c00537563636573730000011b033b2c00000004`
- `referenced@0x202d` (bytes, 17 bytes, VA 0x202d): `25373973004661696c0053756363657373`
- `referenced@0x202d` (bytes, 21 bytes, VA 0x202d): `25373973004661696c00537563636573730000011b`
- `referenced@0x202d` (bytes, 84 bytes, VA 0x202d): `25373973004661696c00537563636573730000011b033b2c00000004000000e0…`
- `referenced@0x2032` (bytes, 5 bytes, VA 0x2032): `4661696c00`
- `referenced@0x2032` (bytes, 28 bytes, VA 0x2032): `4661696c00537563636573730000011b033b2c00000004000000e0ef`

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
| .note.gnu.build-id | 0x350 | 0x350 | 36 | R-- | 4.057 |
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
| .text | 0x1080 | 0x1080 | 445 | R-X | 5.296 |
| .fini | 0x1240 | 0x1240 | 9 | R-X | 2.503 |
| .rodata | 0x2000 | 0x2000 | 63 | R-- | 4.355 |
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
| .symtab | 0x0 | 0x3050 | 960 | --- | 1.74 |
| .strtab | 0x0 | 0x3410 | 552 | --- | 4.911 |
| .shstrtab | 0x0 | 0x3638 | 282 | --- | 4.263 |

## 8. Hypotheses

- **xor-single** (high): Single-byte / repeating-key XOR
  - evidence: signal transform_xor=True
  - evidence: signal xor_loop=True
- **reversed-string** (medium): Reversed string
  - evidence: signal reversed_flag=True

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
- Evidence: main score=22.5; register_tm_clones score=0.22; frame_dummy score=0.06; _init score=0.0
- Expected: decompiled/*.c for prioritised functions, string xrefs, imports
- If it fails: r2 pdf / capstone disassembly in disassembly/; open the GUI manually

**3. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets** _(module transformations, outcome: pending)_
- Discovered: 2 candidate byte arrays/constants in data sections
- Why it matters: encoded flags are usually stored as a byte array that the check transforms (xor/add/rol/base64) before comparing
- Evidence: .rodata+0x10 len=46 H=4.83; stack-array@0x11cd len=8 H=None
- Expected: decoded flag candidates with exact transform chain
- If it fails: reconstruct the transform from decompiled code and use the Pipeline API / Z3

**4. Z3 bit-vector model (template generated for review)** _(module constraints, outcome: pending)_
- Discovered: arithmetic/bitwise-heavy validation (xor_loop)
- Why it matters: when each input byte is mixed with others, a constraint solver recovers the input faster than manual inversion
- Evidence: main: mul/div=0 xor=1 cmp=3; register_tm_clones: mul/div=0 xor=0 cmp=1; frame_dummy: mul/div=0 xor=0 cmp=0
- Expected: a model that satisfies all transcribed constraints
- If it fails: check sign/overflow semantics (use wider bit-vectors), split constraints, or use angr

**5. angr explore(find=success, avoid=failure) with symbolic stdin** _(module symbolic_analysis, outcome: skipped)_
- Discovered: success branch refs ['0x1227'], failure refs ['0x11b7', '0x1202']
- Why it matters: a single success path guarded by input-dependent branches is the textbook angr case
- Evidence: 8 functions; input via stdin; length from strlen compare: 21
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
| radare2 | ok | 0.02 | 13 functions |
| ghidra | ok | 4.83 |  |
| transformations | ok | 0.4 |  |
| constraints | ok |  |  |
| symbolic_analysis | ok |  |  |
| resource_extraction | ok |  |  |
| flag_detection | ok |  |  |

**Backend comparison / disagreements:**

- Ghidra image base offset 0x100000 (PIE): Ghidra address = file address + 0x100000
- function count: capstone=8 ghidra=23 (common 8)
- 6 functions found only by Ghidra (unreached by direct calls - indirect calls, tail calls or jump tables): 0x1020, 0x1030, 0x1040, 0x1050, 0x1060, 0x1070
- top functions - ghidra: main(33), _init(0), FUN_00101020(0), puts(0), strlen(0) | capstone: main(22.5), register_tm_clones(0.22), frame_dummy(0.06), _init(0.0), _start(0.0)
- function count: capstone=8 r2=13 common=8

## 11. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e05_multilayer
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e05_multilayer
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e05_multilayer
checksec --output=json --file=/home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e05_multilayer
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e05_multilayer
r2 -2 -q -e log.level=0 -c 'e scr.color=0; e bin.relocs.apply=true; aaa; ij; aflj; izj; iij; iEj; iSj' /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e05_multilayer
/usr/share/ghidra/support/analyzeHeadless /tmp/revtk_ghidra_07cs0a34 revtk -import /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e05_multilayer -overwrite -scriptPath /home/gautam/THM/AI/rev-toolkit/ghidra_scripts -postScript ExportAnalysis.java /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e05_multilayer/ghidra 25 0x101169,0x101169,0x1010e0,0x101160 30 -deleteProject -analysisTimeoutPerFile 119 -max-cpu 4
```

## 12. Manual next steps

1. Edit constraints/z3_template.py (or spec_template.yaml) with the equations from the decompiled check, then run it. The tool will not invent equations it did not see.
2. Symbolic execution looks appropriate: review and run /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e05_multilayer/practice_solvers/angr_solve.py (or re-run with --symbolic).
3. Read main @ 0x1169 (score 22.5: references prompt/password string; reads input: __isoc23_scanf; checks length (strlen)). Ghidra: press G, enter 0x1169. r2: `s 0x1169; pdf`.
4. Read register_tm_clones @ 0x10e0 (score 0.22: bit shifts/rotations; (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x10e0. r2: `s 0x10e0; pdf`.
5. Read frame_dummy @ 0x1160 (score 0.06: 1 loop(s); (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x1160. r2: `s 0x1160; pdf`.
6. [xor-single] Find the key (immediate in the loop, or derive from known prefix 'flag{' ^ ciphertext)
7. [xor-single] Check key length by looking for i % N in the loop
8. [reversed-string] Reverse the candidate; check index order in the compare loop (i vs n-1-i)

## 13. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
