# Reverse engineering report: `t14_go`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | ELF 64-bit LSB executable, x86-64, version 1 (SYSV), statically linked, Go BuildID=m0GKe1HLpgEN-jBYprxP/pDbtfOZyJWfTtxs2AFS_/VtPGwgmhBruXYNXi7Mjg/oE1pohac6ICztqnn6UGE, BuildID[sha1]=e2b7358db3d7da835ba33361921ad0f27d35a6d7, stripped |
| Format | elf |
| Size | 1601698 |
| SHA-256 | 6653ce83f36d1032c3133c76dfbdddf9abbc2391a6e2db3a084eee13df7a8a15 |
| MD5 | dd6b7c4d5e9c4fc9674a42a72fd4065d |
| Architecture | x86_64 64-bit little |
| Entry point | 0x480900 |
| main() | 0x4a0200 |
| Language/compiler | go |
| Stripped | True |
| Static | True |
| Entropy | 6.0515 |
| Suspected category | basic |
| Analysis time | 5.7 s (quick mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| medium | unverified | `flag{g0_r3v3rs1ng}` | referenced@0x57c800 | transformation search | 0x17c800 / 0x57c800 | xor 0x21 |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Character-by-character validation | basic | 6.0 | high | signal char_checks=True; signal many_printable_cmps=True |
| Single-byte / repeating-key XOR | encoding | 6.0 | high | signal transform_xor=True; signal xor_loop=True |
| Stack-constructed strings | basic | 4.0 | low | signal stack_strings=True |
| Control-flow flattening / OLLVM | advanced | 4.0 | low | signal cff_suspected=True |
| Anti-debugging indicators | advanced | 4.0 | high | hypothesis anti-debugging; signal rdtsc=True |
| State machine / maze | algorithm | 3.0 | low | string 'runtime.newAllocBits' |
| Go binary | platform | 3.0 | medium | language ['go'] |
| Stripped binary | advanced | 1.0 | low | stripped=True |
| Statically linked binary | advanced | 1.0 | low | static=True |

## 4. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `main.main` | 0x4a0200 | 38.0 | references success message; references failure message; references flag-like string; 4 loop(s) |
| 2 | `internal/bisect.New` | 0x490fc0 | 5.38 | 8 byte-vs-constant compares (char-by-char check); 2 xor operations; bit shifts/rotations; 8 loop(s) |
| 3 | `internal/strconv.AppendComplex` | 0x403e00 | 4.97 | references failure message; 1 byte-vs-constant compares (char-by-char check); bit shifts/rotations; 1 loop(s) |
| 4 | `runtime.(*hexdumper).flushLine` | 0x418780 | 4.92 | 5 byte-vs-constant compares (char-by-char check); bit shifts/rotations; 18 loop(s); dispatch-loop shape (switch inside loop) - possible VM |
| 5 | `internal/bisect.Hash` | 0x492580 | 4.88 | 18 xor operations; bit shifts/rotations; 44 loop(s); magic constants: FNV-1 64 offset basis, FNV-1 64 prime |
| 6 | `runtime.growslice` | 0x47ae40 | 4.25 | 8 byte-vs-constant compares (char-by-char check); bit shifts/rotations; 4 loop(s); (down-weighted: runtime/CRT name) |
| 7 | `internal/runtime/cgroup.parseCPUMount` | 0x4090a0 | 4.22 | 5 byte-vs-constant compares (char-by-char check); 2 xor operations; bit shifts/rotations; 9 loop(s) |
| 8 | `fmt.(*fmt).fmtInteger` | 0x499580 | 4.12 | 1 byte-vs-constant compares (char-by-char check); bit shifts/rotations; 9 loop(s); dispatch-loop shape (switch inside loop) - possible VM |
| 9 | `runtime.goroutineheader` | 0x46b800 | 4.0 | 1 byte-vs-constant compares (char-by-char check); bit shifts/rotations; 4 loop(s); dispatch-loop shape (switch inside loop) - possible VM |
| 10 | `fmt.(*fmt).fmtFloat` | 0x49a560 | 3.8 | 7 byte-vs-constant compares (char-by-char check); bit shifts/rotations; 8 loop(s); (down-weighted: runtime/CRT name) |
| 11 | `runtime.scanstack` | 0x42bc40 | 3.75 | 1 byte-vs-constant compares (char-by-char check); 13 loop(s); dispatch-loop shape (switch inside loop) - possible VM; (down-weighted: runtime/CRT name) |
| 12 | `reflect.Value.Pointer` | 0x48d820 | 3.62 | references failure message; 1 loop(s); dispatch-loop shape (switch inside loop) - possible VM; (down-weighted: runtime/CRT name) |
| 13 | `reflect.Value.UnsafePointer` | 0x48dcc0 | 3.62 | references failure message; 1 loop(s); dispatch-loop shape (switch inside loop) - possible VM; (down-weighted: runtime/CRT name) |
| 14 | `internal/cpu.processOptions` | 0x401a00 | 3.5 | 4 byte-vs-constant compares (char-by-char check); bit shifts/rotations; 16 loop(s); (down-weighted: runtime/CRT name) |
| 15 | `internal/strconv.bigFtoa` | 0x404d60 | 3.5 | 2 byte-vs-constant compares (char-by-char check); 2 loop(s); dispatch-loop shape (switch inside loop) - possible VM; (down-weighted: runtime/CRT name) |

## 5. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x159b5 | 0x4159b5 | .text | `debugCal` | - |
| 0x15a14 | 0x415a14 | .text | `debugCal` | - |
| 0x15a7a | 0x415a7a | .text | `debugCalH9` | - |
| 0x15ad0 | 0x415ad0 | .text | `debugCalH9` | - |
| 0x15b12 | 0x415b12 | .text | `debugCalH9` | - |
| 0x1664b | 0x41664b | .text | `D${1` | - |
| 0x1d6e4 | 0x41d6e4 | .text | `v{UH` | - |
| 0x311c4 | 0x4311c4 | .text | `v{UH` | - |
| 0x42284 | 0x442284 | .text | `v{UH` | - |
| 0x4a0e4 | 0x44a0e4 | .text | `v{UH` | - |
| 0x4a2a1 | 0x44a2a1 | .text | `GODEBUG=H9` | - |
| 0x5b7e4 | 0x45b7e4 | .text | `v{UH` | - |
| 0x64ad9 | 0x464ad9 | .text | `{'H)` | - |
| 0x6fce4 | 0x46fce4 | .text | `v{UH` | - |
| 0x889f0 | 0x4889f0 | .text | `{@H9` | - |
| 0x8d2ea | 0x48d2ea | .text | `uJH9{` | - |
| 0x95e24 | 0x495e24 | .text | `v{UH` | - |
| 0x979e4 | 0x4979e4 | .text | `v{UH` | - |
| 0xa1332 | 0x4a1332 | .rodata | `Flag` | - |
| 0xa1386 | 0x4a1386 | .rodata | `flag` | - |
| 0xa1524 | 0x4a1524 | .rodata | `flag` | - |
| 0xa16b7 | 0x4a16b7 | .rodata | `TFlag` | - |
| 0xa177b | 0x4a177b | .rodata | `valid` | - |
| 0xa1823 | 0x4a1823 | .rodata | `check` | - |
| 0xa1d8a | 0x4a1d8a | .rodata | `verify` | - |
| 0xa1dea | 0x4a1dea | .rodata | `secret` | - |
| 0xa2269 | 0x4a2269 | .rodata | `success` | - |
| 0xa22f0 | 0x4a22f0 | .rodata | `IsValid` | - |
| 0xa22f9 | 0x4a22f9 | .rodata | `MapKeys` | - |
| 0xa2392 | 0x4a2392 | .rodata | `keyHash` | - |
| 0xa24a9 | 0x4a24a9 | .rodata | `sortkey` | - |
| 0xa26b1 | 0x4a26b1 | .rodata | `fmtFlags` | - |
| 0xa2747 | 0x4a2747 | .rodata | `throwing` | - |
| 0xa3057 | 0x4a3057 | .rodata | `	reentered` | - |
| 0xa318d | 0x4a318d | .rodata | `clearflags` | - |
| 0xa3259 | 0x4a3259 | .rodata | `checkValid` | - |
| 0xa3265 | 0x4a3265 | .rodata | `*struct {}` | - |
| 0xa32b9 | 0x4a32b9 | .rodata | `winsyscall` | - |
| 0xa3325 | 0x4a3325 | .rodata | `SetIterKey` | - |
| 0xa357d | 0x4a357d | .rodata | `checkempty` | - |

**Stack strings (rebuilt from mov-immediate sequences):**

- 0x41663a: `runtime error: `
- 0x417cce: `/dev/null`
- 0x45b2e0: `memprofi`
- 0x491cab: `[bisect-match 0x`

**Decoded strings:**

- reverse: `s.sweepgen= allocCount page summarytimer_deletens}` → `timil etyb-=langisg>-m deliaf 46sac=ffotpmeerp =tiawnomsys =m :pesaeler=sutats>-`
- reverse: `sigaction failedinvalid argumentinvalid exchangeob` → `tpmeerp cnysa ni enod ton :PhcaErof=g  :gteg :emitnur=pg :pg   :emitnuregnar fo `

## 6. Relevant constants (with origin)

- `.rodata+0x3` (bytes, 2617 bytes, VA 0x4a1003): `015f00017600016e01014600017500016600017001015200017300016900016d…`
- `.rodata+0xa48` (bytes, 99 bytes, VA 0x4a1a48): `0106416c69676e5f01064743446174610106556e777261700006666d74536278…`
- `.rodata+0xab9` (bytes, 114 bytes, VA 0x4a1ab9): `06696e526f6f74010652656164417400067077726974650006636c6f73656400…`
- `.rodata+0xb41` (bytes, 194 bytes, VA 0x4a1b41): `066c6f6f6b757000066572726f727301064c6f6f6b757001064f666673657400…`
- `.rodata+0xc79` (bytes, 42 bytes, VA 0x4a1c79): `06756e7061636b000673686172656400066e6f436f7079000676696374696d00…`
- `.rodata+0xcd1` (bytes, 570 bytes, VA 0x4a1cd1): `062a6572726f7200062a75696e743800062a696e74313600062a696e74333200…`
- `.rodata+0x1019` (bytes, 74 bytes, VA 0x4a2019): `0672776c6f636b0006696f766563730006697346696c65010641636365707401…`
- `.rodata+0x1081` (bytes, 18 bytes, VA 0x4a2081): `06726563656e740006626973656374402f49`
- `.rodata+0x10a0` (bytes, 35 bytes, VA 0x4a20a0): `010648617354616701064d636f756e74010658636f756e740106466c6f617473…`
- `.rodata+0x10d8` (bytes, 43 bytes, VA 0x4a20d8): `0106537472696465000667726f75707300067265686173680006646972507472…`
- `.rodata+0x1118` (bytes, 11 bytes, VA 0x4a2118): `0106456e61626c65602a40`
- `.rodata+0x1140` (bytes, 11 bytes, VA 0x4a2140): `01064f7061717565200441`
- `.rodata+0x1150` (bytes, 27 bytes, VA 0x4a2150): `0106496e697436340106526566696c6c0106526573656564402241`
- `.rodata+0x1189` (bytes, 10 bytes, VA 0x4a2189): `06656e61626c65002f49`
- `.rodata+0x35b1` (bytes, 18 bytes, VA 0x4a45b1): `0e2a66756e63282920737472696e67003540`
- Magic constants in code: ChaCha/Salsa 'expa', ChaCha/Salsa 'nd 3', FNV-1 64 offset basis, FNV-1 64 prime

## 7. Binary structure & protections

| Protection | Value |
|---|---|
| PIE | False |
| NX | True |
| Canary | False |
| RELRO | none |
| FORTIFY | False |
| Stripped | True |
| Static | True |
| Debug info | False |
| RWX segments | [] |

_For reversing, Stripped/Static/Debug-info/TLS-callbacks matter; NX, canary, RELRO, CFG are exploitation mitigations and can be ignored when reconstructing validation logic._

**Anomalies:**

- non-standard section .go.fipsinfo (RW-, entropy 4.302)
- non-standard section .go.module (RW-, entropy 2.081)

| Section | VA | Offset | Size | Perm | Entropy |
|---|---|---|---|---|---|
| .note.go.buildid | 0x400f78 | 0xf78 | 100 | R-- | 5.463 |
| .note.gnu.build-id | 0x400fdc | 0xfdc | 36 | R-- | 4.136 |
| .text | 0x401000 | 0x1000 | 652369 | R-X | 6.23 |
| .rodata | 0x4a1000 | 0xa1000 | 223714 | R-- | 4.635 |
| .gopclntab | 0x4d79e8 | 0xd79e8 | 668981 | R-- | 5.606 |
| .typelink | 0x57af20 | 0x17af20 | 2060 | R-- | 4.18 |
| .itablink | 0x57b740 | 0x17b740 | 144 | R-- | 2.172 |
| .go.buildinfo | 0x57c000 | 0x17c000 | 784 | RW- | 5.284 |
| .go.fipsinfo | 0x57c320 | 0x17c320 | 120 | RW- | 4.302 |
| .go.module | 0x57c3a0 | 0x17c3a0 | 592 | RW- | 2.081 |
| .noptrdata | 0x57c600 | 0x17c600 | 19970 | RW- | 7.163 |
| .data | 0x581420 | 0x181420 | 22386 | RW- | 1.748 |
| .bss | 0x586ba0 | 0x186ba0 | 132312 | RW- | 0.0 |
| .noptrbss | 0x5a7080 | 0x1a7080 | 87488 | RW- | 0.0 |
| .shstrtab | 0x0 | 0x187000 | 162 | --- | 4.128 |

## 8. Hypotheses

- **anti-debugging** (low): Anti-debugging / anti-analysis indicators present
  - evidence: rdtsc timing instruction
- **char-by-char** (high): Character-by-character validation
  - evidence: signal char_checks=True
  - evidence: signal many_printable_cmps=True
- **xor-single** (high): Single-byte / repeating-key XOR
  - evidence: signal transform_xor=True
  - evidence: signal xor_loop=True
- **stack-strings** (low): Stack-constructed strings
  - evidence: signal stack_strings=True
- **control-flow-flattening** (low): Control-flow flattening / OLLVM
  - evidence: signal cff_suspected=True
- **anti-debugging** (high): Anti-debugging indicators
  - evidence: hypothesis anti-debugging
  - evidence: signal rdtsc=True
- **state-machine** (low): State machine / maze
  - evidence: string 'runtime.newAllocBits'
- **go-binary** (medium): Go binary
  - evidence: language ['go']
- **stripped** (low): Stripped binary
  - evidence: stripped=True

## 9. Investigation methodology (decision log)

**1. activate elf_analysis** _(module elf_analysis, outcome: pending)_
- Discovered: ELF header (\x7fELF)
- Why it matters: ELF structure gives architecture, linking, symbols, imports and protections
- Evidence: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), statically linked, Go BuildID=m0GKe1HLpgEN-jBYprxP/pDbtfOZyJWfTtxs2
- Expected: sections, imports (PLT map), protections, compiler & language indicators
- If it fails: use readelf -a / LIEF manually if pyelftools cannot parse a malformed header

**2. parse pclntab to recover function names, focus on main.* package** _(module go_analysis, outcome: pending)_
- Discovered: Go build info / .gopclntab present
- Why it matters: Go binaries are huge and statically linked; the runtime hides the few main.* functions that matter
- Evidence: go
- Expected: named main.* functions, Go version, build info
- If it fails: GoReSym / Ghidra Go analyzer (Ghidra 11+ recovers names automatically)

**3. function discovery via entry point/__libc_start_main + call targets, rank by string xrefs and compare/input imports** _(module static_analysis, outcome: pending)_
- Discovered: no .symtab (stripped)
- Why it matters: function names are gone, so the validation routine must be located by behaviour rather than by name
- Evidence: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), statically linked, Go BuildID=m0GKe1HLpgEN-jBYp
- Expected: main() address and a ranked list of candidate validation functions
- If it fails: Ghidra auto-analysis + manual xref from success string

**4. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets** _(module transformations, outcome: pending)_
- Discovered: 773 candidate byte arrays/constants in data sections
- Why it matters: encoded flags are usually stored as a byte array that the check transforms (xor/add/rol/base64) before comparing
- Evidence: .rodata+0x3 len=2617 H=5.06; .rodata+0xa48 len=99 H=4.76; .rodata+0xab9 len=114 H=4.43; .rodata+0xb41 len=194 H=4.57; .rodata+0xc79 len=42 H=4.45
- Expected: decoded flag candidates with exact transform chain
- If it fails: reconstruct the transform from decompiled code and use the Pipeline API / Z3

**5. Z3 bit-vector model (template generated for review)** _(module constraints, outcome: pending)_
- Discovered: arithmetic/bitwise-heavy validation (xor_loop, shift_rot)
- Why it matters: when each input byte is mixed with others, a constraint solver recovers the input faster than manual inversion
- Evidence: main.main: mul/div=0 xor=1 cmp=4; internal/bisect.New: mul/div=1 xor=2 cmp=60; internal/strconv.AppendComplex: mul/div=0 xor=0 cmp=11
- Expected: a model that satisfies all transcribed constraints
- If it fails: check sign/overflow semantics (use wider bit-vectors), split constraints, or use angr

## 10. Module status

| Module | State | Time (s) | Note |
|---|---|---|---|
| identification | ok | 0.04 |  |
| elf_analysis | ok | 0.12 |  |
| packing_detection | ok | 0.02 |  |
| strings | ok | 0.15 |  |
| decode_strings | ok | 0.01 |  |
| data_blobs | ok |  |  |
| stack_strings | ok | 0.86 |  |
| go_analysis | ok |  |  |
| static_capstone | ok | 1.57 |  |
| ghidra | skipped |  | quick mode |
| radare2 | skipped |  | quick mode |
| transformations | ok | 2.79 |  |
| constraints | ok |  |  |
| symbolic_analysis | ok |  |  |
| resource_extraction | ok | 0.06 |  |
| flag_detection | ok | 0.02 |  |

## 11. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t14_go
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t14_go
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t14_go
checksec --output=json --file=/home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t14_go
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t14_go
```

## 12. Manual next steps

1. Edit constraints/z3_template.py (or spec_template.yaml) with the equations from the decompiled check, then run it. The tool will not invent equations it did not see.
2. Read main.main @ 0x4a0200 (score 38.0: references success message; references failure message; references flag-like string). Ghidra: press G, enter 0x4a0200. r2: `s 0x4a0200; pdf`.
3. Read internal/bisect.New @ 0x490fc0 (score 5.38: 8 byte-vs-constant compares (char-by-char check); 2 xor operations; bit shifts/rotations). Ghidra: press G, enter 0x490fc0. r2: `s 0x490fc0; pdf`.
4. Read internal/strconv.AppendComplex @ 0x403e00 (score 4.97: references failure message; 1 byte-vs-constant compares (char-by-char check); bit shifts/rotations). Ghidra: press G, enter 0x403e00. r2: `s 0x403e00; pdf`.
5. Ghidra results unavailable – open the binary in the Ghidra GUI or run with --deep.
6. [anti-debugging] Locate the check (xref to ptrace/IsDebuggerPresent) and note what it changes – some challenges alter the KEY when a debugger is detected
7. [anti-debugging] Study statically, or in the sandbox patch the conditional jump on a COPY
8. [char-by-char] Read the compare chain; map each buffer index to the immediate compared
9. [char-by-char] Undo any per-byte transform applied between the load and the compare
10. [xor-single] Find the key (immediate in the loop, or derive from known prefix 'flag{' ^ ciphertext)
11. [xor-single] Check key length by looking for i % N in the loop
12. [stack-strings] Concatenate mov-immediate writes in stack-offset order (little-endian immediates)
13. [control-flow-flattening] Identify the state variable and dispatcher; trace state transitions; or treat as black box
14. [anti-debugging] Locate the check; note if it alters keys instead of exiting; patch a copy or analyse statically
15. [state-machine] Dump the transition table/maze; solve with BFS
16. [go-binary] Recover names from pclntab; read main.* only; Go strings are (ptr,len) not NUL-terminated
17. [stripped] main = first argument of __libc_start_main (rdi on x86-64)
18. [stripped] Navigate from success string xrefs

## 13. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
