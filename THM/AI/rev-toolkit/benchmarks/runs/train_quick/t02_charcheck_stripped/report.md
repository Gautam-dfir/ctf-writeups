# Reverse engineering report: `t02_charcheck_stripped`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=d169c18fa772d2a0780e40eb2b0c71a13ce5b6db, for GNU/Linux 3.2.0, stripped |
| Format | elf |
| Size | 14488 |
| SHA-256 | 289b1b08d36a9512371ac4c50fa1fb89a086c043a4831f1e45e80c09470436f0 |
| MD5 | 67f3c47fc681a21ad3cd01d019937b16 |
| Architecture | x86_64 64-bit little |
| Entry point | 0x1080 |
| main() | 0x1344 |
| Language/compiler | c / GCC: (Debian 15.3.0-2) 15.3.0 |
| Stripped | True |
| Static | False |
| Entropy | 1.5287 |
| Suspected category | basic |
| Analysis time | 0.42 s (quick mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| medium | unverified | `flag{ch4r_by_ch4r}` | sub_1169@0x1169 | char-by-char compare reconstruction (capstone) | - / 0x119c | identity |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Reconstructed logic

- **char-by-char comparison** in `sub_1169`: `flag{ch4r_by_ch4r}` (coverage 1.0) 

## 4. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Character-by-character validation | basic | 8.0 | high | signal char_checks=True; signal many_printable_cmps=True; reconstruction of type char-by-char |
| Stripped binary | advanced | 1.0 | low | stripped=True |

## 5. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `main` | 0x1344 | 47.0 | references success message; references failure message; references flag-like string; references prompt/password string |
| 2 | `sub_1169` | 0x1169 | 20.0 | checks length (strlen); 18 byte-vs-constant compares (char-by-char check) |
| 3 | `sub_10b0` | 0x10b0 | 5.4 | bit shifts/rotations; 1 loop(s); dispatch-loop shape (switch inside loop) - possible VM |

## 6. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x2004 | 0x2004 | .rodata | `Enter flag: ` | main |
| 0x2016 | 0x2016 | .rodata | `Correct!` | main |
| 0x201f | 0x201f | .rodata | `Wrong!` | main |

## 7. Relevant constants (with origin)

- `.rodata+0x0` (bytes, 37 bytes, VA 0x2000): `01000200456e74657220666c61673a20002536337300436f7272656374210057…`
- `referenced@0x2004` (bytes, 13 bytes, VA 0x2004): `456e74657220666c61673a2000`
- `referenced@0x2004` (bytes, 36 bytes, VA 0x2004): `456e74657220666c61673a20002536337300436f7272656374210057726f6e67…`
- `referenced@0x2004` (bytes, 24 bytes, VA 0x2004): `456e74657220666c61673a20002536337300436f72726563`
- `referenced@0x2004` (bytes, 12 bytes, VA 0x2004): `456e74657220666c61673a20`
- `referenced@0x2004` (bytes, 33 bytes, VA 0x2004): `456e74657220666c61673a20002536337300436f7272656374210057726f6e67…`
- `referenced@0x2004` (bytes, 18 bytes, VA 0x2004): `456e74657220666c61673a20002536337300`
- `referenced@0x2004` (bytes, 72 bytes, VA 0x2004): `456e74657220666c61673a20002536337300436f7272656374210057726f6e67…`
- `referenced@0x2011` (bytes, 5 bytes, VA 0x2011): `2536337300`
- `referenced@0x2011` (bytes, 36 bytes, VA 0x2011): `2536337300436f7272656374210057726f6e6721000000011b033b3400000005…`
- `referenced@0x2011` (bytes, 24 bytes, VA 0x2011): `2536337300436f7272656374210057726f6e672100000001`
- `referenced@0x2011` (bytes, 20 bytes, VA 0x2011): `2536337300436f7272656374210057726f6e6721`
- `referenced@0x2011` (bytes, 18 bytes, VA 0x2011): `2536337300436f7272656374210057726f6e`
- `referenced@0x2011` (bytes, 72 bytes, VA 0x2011): `2536337300436f7272656374210057726f6e6721000000011b033b3400000005…`
- `referenced@0x2016` (bytes, 9 bytes, VA 0x2016): `436f72726563742100`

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
| .text | 0x1080 | 0x1080 | 810 | R-X | 5.089 |
| .fini | 0x13ac | 0x13ac | 9 | R-X | 2.503 |
| .rodata | 0x2000 | 0x2000 | 38 | R-- | 4.261 |
| .eh_frame_hdr | 0x2028 | 0x2028 | 52 | R-- | 3.249 |
| .eh_frame | 0x2060 | 0x2060 | 204 | R-- | 3.8 |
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

**3. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets** _(module transformations, outcome: pending)_
- Discovered: 1 candidate byte arrays/constants in data sections
- Why it matters: encoded flags are usually stored as a byte array that the check transforms (xor/add/rol/base64) before comparing
- Evidence: .rodata+0x0 len=37 H=4.3
- Expected: decoded flag candidates with exact transform chain
- If it fails: reconstruct the transform from decompiled code and use the Pipeline API / Z3

**4. angr explore(find=success, avoid=failure) with symbolic stdin** _(module symbolic_analysis, outcome: skipped)_
- Discovered: success branch refs ['0x138b'], failure refs ['0x1394']
- Why it matters: a single success path guarded by input-dependent branches is the textbook angr case
- Evidence: 4 functions; input via stdin; length from strlen compare: 18
- Expected: concrete input that reaches the success message
- If it fails: path explosion/unsupported calls -> hook functions, constrain length/charset, or use Z3 on the transcribed check

## 11. Module status

| Module | State | Time (s) | Note |
|---|---|---|---|
| identification | ok |  |  |
| elf_analysis | ok | 0.09 |  |
| packing_detection | ok |  |  |
| strings | ok |  |  |
| decode_strings | ok |  |  |
| data_blobs | ok |  |  |
| stack_strings | ok |  |  |
| static_capstone | ok |  |  |
| ghidra | skipped |  | quick mode |
| radare2 | skipped |  | quick mode |
| transformations | ok | 0.28 |  |
| constraints | ok |  |  |
| symbolic_analysis | ok |  |  |
| resource_extraction | ok |  |  |
| flag_detection | ok |  |  |

## 12. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t02_charcheck_stripped
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t02_charcheck_stripped
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t02_charcheck_stripped
checksec --output=json --file=/home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t02_charcheck_stripped
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t02_charcheck_stripped
```

## 13. Manual next steps

1. Symbolic execution looks appropriate: review and run /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t02_charcheck_stripped/practice_solvers/angr_solve.py (or re-run with --symbolic).
2. Read main @ 0x1344 (score 47.0: references success message; references failure message; references flag-like string). Ghidra: press G, enter 0x1344. r2: `s 0x1344; pdf`.
3. Read sub_1169 @ 0x1169 (score 20.0: checks length (strlen); 18 byte-vs-constant compares (char-by-char check)). Ghidra: press G, enter 0x1169. r2: `s 0x1169; pdf`.
4. Read sub_10b0 @ 0x10b0 (score 5.4: bit shifts/rotations; 1 loop(s); dispatch-loop shape (switch inside loop) - possible VM). Ghidra: press G, enter 0x10b0. r2: `s 0x10b0; pdf`.
5. Ghidra results unavailable – open the binary in the Ghidra GUI or run with --deep.
6. [char-by-char] Read the compare chain; map each buffer index to the immediate compared
7. [char-by-char] Undo any per-byte transform applied between the load and the compare
8. [stripped] main = first argument of __libc_start_main (rdi on x86-64)
9. [stripped] Navigate from success string xrefs

## 14. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
