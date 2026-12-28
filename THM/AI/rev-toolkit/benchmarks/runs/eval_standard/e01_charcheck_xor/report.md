# Reverse engineering report: `e01_charcheck_xor`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=b75cf05480032edc1539523c205a9a7802e145a0, for GNU/Linux 3.2.0, stripped |
| Format | elf |
| Size | 14488 |
| SHA-256 | 34dc374932a1813fae3ad6c182d2d9e77f2a58598904ad9e94d9476b8cb88ff2 |
| MD5 | 4f58ce4538347711abe9b6e4e78e602b |
| Architecture | x86_64 64-bit little |
| Entry point | 0x1080 |
| main() | 0x12e0 |
| Language/compiler | c / GCC: (Debian 15.3.0-2) 15.3.0 |
| Stripped | True |
| Static | False |
| Entropy | 1.4798 |
| Suspected category | basic |
| Analysis time | 5.2 s (standard mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| medium | unverified | `CTF{x0r_chks!}` | sub_1169@0x1169 | char-by-char compare reconstruction (capstone) | - / 0x1198 | identity |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Reconstructed logic

- **char-by-char comparison** in `sub_1169`: `CTF{x0r_chks!}` (coverage 1.0) 

## 4. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Character-by-character validation | basic | 8.0 | high | signal char_checks=True; signal many_printable_cmps=True; reconstruction of type char-by-char |
| Stripped binary | advanced | 1.0 | low | stripped=True |

## 5. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `sub_1169` | 0x1169 | 18.0 | checks length (strlen); 14 byte-vs-constant compares (char-by-char check) |
| 2 | `main` | 0x12e0 | 14.0 | reads input: __isoc23_scanf; is main() |
| 3 | `sub_10b0` | 0x10b0 | 5.4 | bit shifts/rotations; 1 loop(s); dispatch-loop shape (switch inside loop) - possible VM |

Decompiled output: 3 file(s) in `decompiled/` – e.g. `FUN_001010b0_001010b0.c`, `FUN_00101169_00101169.c`, `FUN_001012e0_001012e0.c`

## 6. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x200c | 0x200c | .rodata | `Congratulations` | main |
| 0x201c | 0x201c | .rodata | `Incorrect` | main |

## 7. Relevant constants (with origin)

- `.rodata+0x0` (bytes, 37 bytes, VA 0x2000): `010002003e20002536337300436f6e67726174756c6174696f6e7300496e636f…`
- `referenced@0x2004` (bytes, 28 bytes, VA 0x2004): `3e20002536337300436f6e67726174756c6174696f6e7300496e636f`
- `referenced@0x2004` (bytes, 33 bytes, VA 0x2004): `3e20002536337300436f6e67726174756c6174696f6e7300496e636f72726563…`
- `referenced@0x2004` (bytes, 14 bytes, VA 0x2004): `3e20002536337300436f6e677261`
- `referenced@0x2004` (bytes, 56 bytes, VA 0x2004): `3e20002536337300436f6e67726174756c6174696f6e7300496e636f72726563…`
- `referenced@0x2007` (bytes, 5 bytes, VA 0x2007): `2536337300`
- `referenced@0x2007` (bytes, 28 bytes, VA 0x2007): `2536337300436f6e67726174756c6174696f6e7300496e636f727265`
- `referenced@0x2007` (bytes, 30 bytes, VA 0x2007): `2536337300436f6e67726174756c6174696f6e7300496e636f7272656374`
- `referenced@0x2007` (bytes, 14 bytes, VA 0x2007): `2536337300436f6e67726174756c`
- `referenced@0x2007` (bytes, 56 bytes, VA 0x2007): `2536337300436f6e67726174756c6174696f6e7300496e636f72726563740000…`
- `referenced@0x200c` (bytes, 16 bytes, VA 0x200c): `436f6e67726174756c6174696f6e7300`
- `referenced@0x200c` (bytes, 28 bytes, VA 0x200c): `436f6e67726174756c6174696f6e7300496e636f7272656374000000`
- `referenced@0x200c` (bytes, 15 bytes, VA 0x200c): `436f6e67726174756c6174696f6e73`
- `referenced@0x200c` (bytes, 25 bytes, VA 0x200c): `436f6e67726174756c6174696f6e7300496e636f7272656374`
- `referenced@0x200c` (bytes, 14 bytes, VA 0x200c): `436f6e67726174756c6174696f6e`

## 8. Binary structure & protections

| Protection | Value |
|---|---|
| PIE | True |
| NX | True |
| Canary | False |
| RELRO | partial |
| FORTIFY | False |
| Stripped | True |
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
| .text | 0x1080 | 0x1080 | 710 | R-X | 5.13 |
| .fini | 0x1348 | 0x1348 | 9 | R-X | 2.503 |
| .rodata | 0x2000 | 0x2000 | 38 | R-- | 4.181 |
| .eh_frame_hdr | 0x2028 | 0x2028 | 52 | R-- | 3.249 |
| .eh_frame | 0x2060 | 0x2060 | 204 | R-- | 3.79 |
| .note.gnu.property | 0x2130 | 0x2130 | 32 | R-- | 2.055 |
| .note.ABI-tag | 0x2150 | 0x2150 | 32 | R-- | 1.561 |
| .init_array | 0x3dd0 | 0x2dd0 | 8 | RW- | 1.061 |
| .fini_array | 0x3dd8 | 0x2dd8 | 8 | RW- | 1.061 |
| .dynamic | 0x3de0 | 0x2de0 | 480 | RW- | 1.456 |
| .got | 0x3fc0 | 0x2fc0 | 40 | RW- | -0.0 |
| .got.plt | 0x3fe8 | 0x2fe8 | 56 | RW- | 1.127 |
| .data | 0x4020 | 0x3020 | 16 | RW- | 0.669 |
| .bss | 0x4030 | 0x3030 | 8 | RW- | 0.0 |
| .comment | 0x0 | 0x3030 | 30 | --- | 4.148 |
| .shstrtab | 0x0 | 0x304e | 266 | --- | 4.268 |

## 9. Hypotheses

- **char-by-char** (high): Character-by-character validation
  - evidence: signal char_checks=True
  - evidence: signal many_printable_cmps=True
  - evidence: reconstruction of type char-by-char
- **stripped** (low): Stripped binary
  - evidence: stripped=True

## 10. Investigation methodology (decision log)

**1. activate elf_analysis** _(module elf_analysis, outcome: pending)_
- Discovered: ELF header (\x7fELF)
- Why it matters: ELF structure gives architecture, linking, symbols, imports and protections
- Evidence: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, Bu
- Expected: sections, imports (PLT map), protections, compiler & language indicators
- If it fails: use readelf -a / LIEF manually if pyelftools cannot parse a malformed header

**2. function discovery via entry point/__libc_start_main + call targets, rank by string xrefs and compare/input imports** _(module static_analysis, outcome: pending)_
- Discovered: no .symtab (stripped)
- Why it matters: function names are gone, so the validation routine must be located by behaviour rather than by name
- Evidence: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-l
- Expected: main() address and a ranked list of candidate validation functions
- If it fails: Ghidra auto-analysis + manual xref from success string

**3. Ghidra headless auto-analysis + decompile main and top-ranked functions** _(module ghidra, outcome: ok)_
- Discovered: native x86_64 code, 4 functions, top candidates ['sub_1169', 'main', 'sub_10b0']
- Why it matters: pseudocode of the candidate functions is the fastest way to reconstruct the validation algorithm
- Evidence: sub_1169 score=18.0; main score=14.0; sub_10b0 score=5.4; sub_1080 score=0.0
- Expected: decompiled/*.c for prioritised functions, string xrefs, imports
- If it fails: r2 pdf / capstone disassembly in disassembly/; open the GUI manually

**4. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets** _(module transformations, outcome: pending)_
- Discovered: 1 candidate byte arrays/constants in data sections
- Why it matters: encoded flags are usually stored as a byte array that the check transforms (xor/add/rol/base64) before comparing
- Evidence: .rodata+0x0 len=37 H=4.22
- Expected: decoded flag candidates with exact transform chain
- If it fails: reconstruct the transform from decompiled code and use the Pipeline API / Z3

**5. angr explore(find=success, avoid=failure) with symbolic stdin** _(module symbolic_analysis, outcome: skipped)_
- Discovered: success branch refs ['0x1327'], failure refs ['0x1330']
- Why it matters: a single success path guarded by input-dependent branches is the textbook angr case
- Evidence: 4 functions; input via stdin; length from strlen compare: 14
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
| radare2 | ok | 0.02 | 11 functions |
| ghidra | ok | 4.64 |  |
| transformations | ok | 0.42 |  |
| constraints | ok |  |  |
| symbolic_analysis | ok |  |  |
| resource_extraction | ok |  |  |
| flag_detection | ok |  |  |

**Backend comparison / disagreements:**

- Ghidra image base offset 0x100000 (PIE): Ghidra address = file address + 0x100000
- function count: capstone=4 ghidra=24 (common 4)
- 11 functions found only by Ghidra (unreached by direct calls - indirect calls, tail calls or jump tables): 0x1000, 0x1020, 0x1030, 0x1040, 0x1050, 0x1060, 0x1070, 0x10e0
- top functions - ghidra: FUN_001012e0(61), _DT_INIT(0), FUN_00101020(0), puts(0), strlen(0) | capstone: sub_1169(18.0), main(14.0), sub_10b0(5.4), sub_1080(0.0)
- function count: capstone=4 r2=11 common=4

## 12. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e01_charcheck_xor
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e01_charcheck_xor
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e01_charcheck_xor
checksec --output=json --file=/home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e01_charcheck_xor
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e01_charcheck_xor
r2 -2 -q -e log.level=0 -c 'e scr.color=0; e bin.relocs.apply=true; aaa; ij; aflj; izj; iij; iEj; iSj' /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e01_charcheck_xor
/usr/share/ghidra/support/analyzeHeadless /tmp/revtk_ghidra_qk6zj8e0 revtk -import /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e01_charcheck_xor -overwrite -scriptPath /home/gautam/THM/AI/rev-toolkit/ghidra_scripts -postScript ExportAnalysis.java /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e01_charcheck_xor/ghidra 25 0x1012e0,0x101169,0x1012e0,0x1010b0 30 -deleteProject -analysisTimeoutPerFile 119 -max-cpu 4
```

## 13. Manual next steps

1. Symbolic execution looks appropriate: review and run /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e01_charcheck_xor/practice_solvers/angr_solve.py (or re-run with --symbolic).
2. Read sub_1169 @ 0x1169 (score 18.0: checks length (strlen); 14 byte-vs-constant compares (char-by-char check)). Ghidra: press G, enter 0x1169. r2: `s 0x1169; pdf`.
3. Read main @ 0x12e0 (score 14.0: reads input: __isoc23_scanf; is main()). Ghidra: press G, enter 0x12e0. r2: `s 0x12e0; pdf`.
4. Read sub_10b0 @ 0x10b0 (score 5.4: bit shifts/rotations; 1 loop(s); dispatch-loop shape (switch inside loop) - possible VM). Ghidra: press G, enter 0x10b0. r2: `s 0x10b0; pdf`.
5. [char-by-char] Read the compare chain; map each buffer index to the immediate compared
6. [char-by-char] Undo any per-byte transform applied between the load and the compare
7. [stripped] main = first argument of __libc_start_main (rdi on x86-64)
8. [stripped] Navigate from success string xrefs

## 14. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
