# Reverse engineering report: `e06_crc_chunks`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=fba678187d9b9e193b0d14b2a96547bab0ce88b1, for GNU/Linux 3.2.0, not stripped |
| Format | elf |
| Size | 16184 |
| SHA-256 | c2366de38db8ba673d8972ec82473a65a294f40aa00dd70f0a0ec3420804d9a2 |
| MD5 | 36a793381193b992cb638ebec01ac99a |
| Architecture | x86_64 64-bit little |
| Entry point | 0x1080 |
| main() | 0x11dc |
| Language/compiler | c / GCC: (Debian 15.3.0-2) 15.3.0 |
| Stripped | False |
| Static | False |
| Entropy | 1.7676 |
| Suspected category | algorithm |
| Analysis time | 8.02 s (standard mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| medium | verified-by-model | `flag{crc_chunk_brut3}` | referenced@0x2010 | CRC32 brute force of 3-byte chunks | - / - | crc32 per 3-byte chunk inverted by exhaustive search |
| low | verified-by-model | `flag{crc_` | referenced@0x2010 | CRC32 brute force (3-byte chunks) | - / - | crc32 inverse |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Reconstructed logic

- **crc32 chunk brute force** in `referenced@0x2010`: `flag{crc_`  
  - 3 chunks of 3 bytes
- **crc32 chunk brute force** in `referenced@0x2010`: `flag{crc_chunk_brut3}`  
  - 7 chunks of 3 bytes

## 4. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Checksum / CRC | algorithm | 4.0 | low | constant ['CRC32 polynomial (reflected)'] |

## 5. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `main` | 0x11dc | 17.5 | reads input: __isoc23_scanf; checks length (strlen); 1 loop(s); is main() |
| 2 | `crc32` | 0x1169 | 6.2 | 2 xor operations; 2 loop(s); magic constants: CRC32 polynomial (reflected) |
| 3 | `register_tm_clones` | 0x10e0 | 0.22 | bit shifts/rotations; (down-weighted: runtime/CRT name) |
| 4 | `frame_dummy` | 0x1160 | 0.06 | 1 loop(s); (down-weighted: runtime/CRT name) |

Decompiled output: 4 file(s) in `decompiled/` – e.g. `crc32_00101169.c`, `frame_dummy_00101160.c`, `main_001011dc.c`, `register_tm_clones_001010e0.c`

## 6. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x2028 | 0x2028 | .rodata | `/qfvflag: ` | main |
| 0x2038 | 0x2038 | .rodata | `wrong` | main |
| 0x203e | 0x203e | .rodata | `correct` | main |

## 7. Relevant constants (with origin)

- `.rodata+0x10` (bytes, 53 bytes, VA 0x2010): `e51be6406894a9aa2d11301d77c89b3831c1d5c09b5874892f716676666c6167…`
- `stack-array@0x1175` (stack-bytes, 12 bytes, VA 0x1175): `000000000000000000000000`
- `stack-array@0x1243` (stack-bytes, 8 bytes, VA 0x1243): `0000000000000000`
- `referenced@0x2010` (bytes, 12 bytes, VA 0x2010): `e51be6406894a9aa2d11301d`
- `referenced@0x2010` (bytes, 28 bytes, VA 0x2010): `e51be6406894a9aa2d11301d77c89b3831c1d5c09b5874892f716676`
- `referenced@0x2010` (bytes, 34 bytes, VA 0x2010): `e51be6406894a9aa2d11301d77c89b3831c1d5c09b5874892f716676666c6167…`
- `referenced@0x2010` (bytes, 21 bytes, VA 0x2010): `e51be6406894a9aa2d11301d77c89b3831c1d5c09b`
- `referenced@0x2010` (bytes, 84 bytes, VA 0x2010): `e51be6406894a9aa2d11301d77c89b3831c1d5c09b5874892f716676666c6167…`
- `referenced@0x2028` (bytes, 11 bytes, VA 0x2028): `2f716676666c61673a2000`
- `referenced@0x2028` (bytes, 28 bytes, VA 0x2028): `2f716676666c61673a2000253739730077726f6e6700636f72726563`
- `referenced@0x2028` (bytes, 10 bytes, VA 0x2028): `2f716676666c61673a20`
- `referenced@0x2028` (bytes, 29 bytes, VA 0x2028): `2f716676666c61673a2000253739730077726f6e6700636f7272656374`
- `referenced@0x2028` (bytes, 21 bytes, VA 0x2028): `2f716676666c61673a2000253739730077726f6e67`
- `referenced@0x2028` (bytes, 84 bytes, VA 0x2028): `2f716676666c61673a2000253739730077726f6e6700636f7272656374000000…`
- `referenced@0x2033` (bytes, 5 bytes, VA 0x2033): `2537397300`
- Magic constants in code: CRC32 polynomial (reflected)

## 8. Binary structure & protections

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
| .text | 0x1080 | 0x1080 | 600 | R-X | 5.46 |
| .fini | 0x12d8 | 0x12d8 | 9 | R-X | 2.503 |
| .rodata | 0x2000 | 0x2000 | 70 | R-- | 4.789 |
| .eh_frame_hdr | 0x2048 | 0x2048 | 52 | R-- | 3.211 |
| .eh_frame | 0x2080 | 0x2080 | 204 | R-- | 3.753 |
| .note.gnu.property | 0x2150 | 0x2150 | 32 | R-- | 2.055 |
| .note.ABI-tag | 0x2170 | 0x2170 | 32 | R-- | 1.561 |
| .init_array | 0x3dd0 | 0x2dd0 | 8 | RW- | 1.061 |
| .fini_array | 0x3dd8 | 0x2dd8 | 8 | RW- | 1.061 |
| .dynamic | 0x3de0 | 0x2de0 | 480 | RW- | 1.452 |
| .got | 0x3fc0 | 0x2fc0 | 40 | RW- | -0.0 |
| .got.plt | 0x3fe8 | 0x2fe8 | 56 | RW- | 1.127 |
| .data | 0x4020 | 0x3020 | 16 | RW- | 0.669 |
| .bss | 0x4030 | 0x3030 | 8 | RW- | 0.0 |
| .comment | 0x0 | 0x3030 | 30 | --- | 4.148 |
| .symtab | 0x0 | 0x3050 | 984 | --- | 1.774 |
| .strtab | 0x0 | 0x3428 | 559 | --- | 4.944 |
| .shstrtab | 0x0 | 0x3657 | 282 | --- | 4.263 |

## 9. Hypotheses

- **checksum-crc** (low): Checksum / CRC
  - evidence: constant ['CRC32 polynomial (reflected)']

## 10. Investigation methodology (decision log)

**1. activate elf_analysis** _(module elf_analysis, outcome: pending)_
- Discovered: ELF header (\x7fELF)
- Why it matters: ELF structure gives architecture, linking, symbols, imports and protections
- Evidence: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, Bu
- Expected: sections, imports (PLT map), protections, compiler & language indicators
- If it fails: use readelf -a / LIEF manually if pyelftools cannot parse a malformed header

**2. Ghidra headless auto-analysis + decompile main and top-ranked functions** _(module ghidra, outcome: ok)_
- Discovered: native x86_64 code, 9 functions, top candidates ['main', 'crc32', 'register_tm_clones']
- Why it matters: pseudocode of the candidate functions is the fastest way to reconstruct the validation algorithm
- Evidence: main score=17.5; crc32 score=6.2; register_tm_clones score=0.22; frame_dummy score=0.06
- Expected: decompiled/*.c for prioritised functions, string xrefs, imports
- If it fails: r2 pdf / capstone disassembly in disassembly/; open the GUI manually

**3. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets** _(module transformations, outcome: pending)_
- Discovered: 3 candidate byte arrays/constants in data sections
- Why it matters: encoded flags are usually stored as a byte array that the check transforms (xor/add/rol/base64) before comparing
- Evidence: .rodata+0x10 len=53 H=5.28; stack-array@0x1175 len=12 H=None; stack-array@0x1243 len=8 H=None
- Expected: decoded flag candidates with exact transform chain
- If it fails: reconstruct the transform from decompiled code and use the Pipeline API / Z3

**4. Z3 bit-vector model (template generated for review)** _(module constraints, outcome: pending)_
- Discovered: arithmetic/bitwise-heavy validation (xor_loop)
- Why it matters: when each input byte is mixed with others, a constraint solver recovers the input faster than manual inversion
- Evidence: main: mul/div=1 xor=0 cmp=3; crc32: mul/div=0 xor=2 cmp=2; register_tm_clones: mul/div=0 xor=0 cmp=1
- Expected: a model that satisfies all transcribed constraints
- If it fails: check sign/overflow semantics (use wider bit-vectors), split constraints, or use angr

**5. angr explore(find=success, avoid=failure) with symbolic stdin** _(module symbolic_analysis, outcome: skipped)_
- Discovered: success branch refs ['0x12c2'], failure refs ['0x122a', '0x128a']
- Why it matters: a single success path guarded by input-dependent branches is the textbook angr case
- Evidence: 9 functions; input via stdin; length from strlen compare: 21
- Expected: concrete input that reaches the success message
- If it fails: path explosion/unsupported calls -> hook functions, constrain length/charset, or use Z3 on the transcribed check

## 11. Module status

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
| radare2 | ok | 0.02 | 14 functions |
| ghidra | ok | 4.89 |  |
| transformations | ok | 2.98 |  |
| constraints | ok |  |  |
| symbolic_analysis | ok |  |  |
| resource_extraction | ok |  |  |
| flag_detection | ok |  |  |

**Backend comparison / disagreements:**

- Ghidra image base offset 0x100000 (PIE): Ghidra address = file address + 0x100000
- function count: capstone=9 ghidra=24 (common 9)
- 6 functions found only by Ghidra (unreached by direct calls - indirect calls, tail calls or jump tables): 0x1020, 0x1030, 0x1040, 0x1050, 0x1060, 0x1070
- top functions - ghidra: main(85), _init(0), FUN_00101020(0), puts(0), strlen(0) | capstone: main(17.5), crc32(6.2), register_tm_clones(0.22), frame_dummy(0.06), _init(0.0)
- function count: capstone=9 r2=14 common=9

## 12. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e06_crc_chunks
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e06_crc_chunks
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e06_crc_chunks
checksec --output=json --file=/home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e06_crc_chunks
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e06_crc_chunks
/usr/share/ghidra/support/analyzeHeadless /tmp/revtk_ghidra_ddg5lxqx revtk -import /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e06_crc_chunks -overwrite -scriptPath /home/gautam/THM/AI/rev-toolkit/ghidra_scripts -postScript ExportAnalysis.java /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e06_crc_chunks/ghidra 25 0x1011dc,0x1011dc,0x101169,0x1010e0,0x101160 30 -deleteProject -analysisTimeoutPerFile 119 -max-cpu 4
r2 -2 -q -e log.level=0 -c 'e scr.color=0; e bin.relocs.apply=true; aaa; ij; aflj; izj; iij; iEj; iSj' /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e06_crc_chunks
```

## 13. Manual next steps

1. Edit constraints/z3_template.py (or spec_template.yaml) with the equations from the decompiled check, then run it. The tool will not invent equations it did not see.
2. Symbolic execution looks appropriate: review and run /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e06_crc_chunks/practice_solvers/angr_solve.py (or re-run with --symbolic).
3. Read main @ 0x11dc (score 17.5: reads input: __isoc23_scanf; checks length (strlen); 1 loop(s)). Ghidra: press G, enter 0x11dc. r2: `s 0x11dc; pdf`.
4. Read crc32 @ 0x1169 (score 6.2: 2 xor operations; 2 loop(s); magic constants: CRC32 polynomial (reflected)). Ghidra: press G, enter 0x1169. r2: `s 0x1169; pdf`.
5. Read register_tm_clones @ 0x10e0 (score 0.22: bit shifts/rotations; (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x10e0. r2: `s 0x10e0; pdf`.
6. [checksum-crc] If CRC is computed over short chunks (1-4 bytes) brute-force each chunk
7. [checksum-crc] CRC is linear – long inputs can be forged/solved with Z3 or crc-reversing tools

## 14. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
