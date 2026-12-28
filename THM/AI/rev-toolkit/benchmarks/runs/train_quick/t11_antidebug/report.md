# Reverse engineering report: `t11_antidebug`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=e2e79bc693ff2392281561782736ffa6123e3589, for GNU/Linux 3.2.0, not stripped |
| Format | elf |
| Size | 16200 |
| SHA-256 | 51361dca80faa4680b5de9a2f7e1a86547a8b7c5b66f3309b2a3a0b554737853 |
| MD5 | 219ffee86fc3afada243591af22fe051 |
| Architecture | x86_64 64-bit little |
| Entry point | 0x1090 |
| main() | 0x1179 |
| Language/compiler | c / GCC: (Debian 15.3.0-2) 15.3.0 |
| Stripped | False |
| Static | False |
| Entropy | 1.6894 |
| Suspected category | encoding |
| Analysis time | 0.38 s (quick mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| medium | unverified | `flag{4nt1_d3bug_k3y}` | referenced@0x2010 | transformation search | 0x2010 / 0x2010 | xor 0x5a |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Single-byte / repeating-key XOR | encoding | 6.0 | high | signal transform_xor=True; signal xor_loop=True |
| Anti-debugging indicators | advanced | 5.0 | high | hypothesis anti-debugging; imports ['ptrace'] |

## 4. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `main` | 0x1179 | 39.5 | references success message; references flag-like string; reads input: __isoc23_scanf; checks length (strlen) |
| 2 | `register_tm_clones` | 0x10f0 | 0.22 | bit shifts/rotations; (down-weighted: runtime/CRT name) |
| 3 | `frame_dummy` | 0x1170 | 0.06 | 1 loop(s); (down-weighted: runtime/CRT name) |

## 5. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x4dc | 0x4dc | .dynstr | `ptrace` | - |
| 0x2020 | 0x2020 | .rodata | `1i#'flag: ` | main |
| 0x2033 | 0x2033 | .rodata | `Correct!` | main |
| 0x34d7 | - | .strtab | `t11_antidebug.c` | - |

## 6. Relevant constants (with origin)

- `.rodata+0x10` (bytes, 43 bytes, VA 0x2010): `3c363b3d216e342e6b053e69382f3d0531692327666c61673a20002536337300…`
- `stack-array@0x1204` (stack-bytes, 8 bytes, VA 0x1204): `0000000000000000`
- `referenced@0x2030` (bytes, 40 bytes, VA 0x2030): `6e6f00436f72726563742100011b033b2800000004000000e4efffff74000000…`
- `referenced@0x2030` (bytes, 20 bytes, VA 0x2030): `6e6f00436f72726563742100011b033b28000000`
- `referenced@0x2030` (bytes, 17 bytes, VA 0x2030): `6e6f00436f72726563742100011b033b28`
- `referenced@0x2030` (bytes, 80 bytes, VA 0x2030): `6e6f00436f72726563742100011b033b2800000004000000e4efffff74000000…`
- `referenced@0x2020` (bytes, 11 bytes, VA 0x2020): `31692327666c61673a2000`
- `referenced@0x2020` (bytes, 40 bytes, VA 0x2020): `31692327666c61673a200025363373006e6f00436f72726563742100011b033b…`
- `referenced@0x2020` (bytes, 20 bytes, VA 0x2020): `31692327666c61673a200025363373006e6f0043`
- `referenced@0x2020` (bytes, 10 bytes, VA 0x2020): `31692327666c61673a20`
- `referenced@0x2020` (bytes, 33 bytes, VA 0x2020): `31692327666c61673a200025363373006e6f00436f72726563742100011b033b…`
- `referenced@0x2020` (bytes, 80 bytes, VA 0x2020): `31692327666c61673a200025363373006e6f00436f72726563742100011b033b…`
- `referenced@0x202b` (bytes, 5 bytes, VA 0x202b): `2536337300`
- `referenced@0x202b` (bytes, 40 bytes, VA 0x202b): `25363373006e6f00436f72726563742100011b033b2800000004000000e4efff…`
- `referenced@0x202b` (bytes, 20 bytes, VA 0x202b): `25363373006e6f00436f72726563742100011b03`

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
| .dynsym | 0x3b8 | 0x3b8 | 264 | R-- | 0.638 |
| .dynstr | 0x4c0 | 0x4c0 | 188 | R-- | 4.686 |
| .gnu.version | 0x57c | 0x57c | 22 | R-- | 1.268 |
| .gnu.version_r | 0x598 | 0x598 | 64 | R-- | 2.474 |
| .rela.dyn | 0x5d8 | 0x5d8 | 192 | R-- | 1.398 |
| .rela.plt | 0x698 | 0x698 | 120 | R-- | 1.093 |
| .init | 0x1000 | 0x1000 | 23 | R-X | 3.915 |
| .plt | 0x1020 | 0x1020 | 96 | R-X | 3.334 |
| .plt.got | 0x1080 | 0x1080 | 8 | R-X | 2.75 |
| .text | 0x1090 | 0x1090 | 478 | R-X | 5.267 |
| .fini | 0x1270 | 0x1270 | 9 | R-X | 2.503 |
| .rodata | 0x2000 | 0x2000 | 60 | R-- | 4.389 |
| .eh_frame_hdr | 0x203c | 0x203c | 44 | R-- | 3.117 |
| .eh_frame | 0x2068 | 0x2068 | 172 | R-- | 3.605 |
| .note.gnu.property | 0x2118 | 0x2118 | 32 | R-- | 2.055 |
| .note.ABI-tag | 0x2138 | 0x2138 | 32 | R-- | 1.561 |
| .init_array | 0x3dd0 | 0x2dd0 | 8 | RW- | 1.061 |
| .fini_array | 0x3dd8 | 0x2dd8 | 8 | RW- | 1.061 |
| .dynamic | 0x3de0 | 0x2de0 | 480 | RW- | 1.452 |
| .got | 0x3fc0 | 0x2fc0 | 40 | RW- | -0.0 |
| .got.plt | 0x3fe8 | 0x2fe8 | 64 | RW- | 1.187 |
| .data | 0x4028 | 0x3028 | 16 | RW- | 0.669 |
| .bss | 0x4038 | 0x3038 | 8 | RW- | 0.0 |
| .comment | 0x0 | 0x3038 | 30 | --- | 4.148 |
| .symtab | 0x0 | 0x3058 | 984 | --- | 1.738 |
| .strtab | 0x0 | 0x3430 | 570 | --- | 4.927 |
| .shstrtab | 0x0 | 0x366a | 282 | --- | 4.263 |

## 8. Hypotheses

- **anti-debugging** (low): Anti-debugging / anti-analysis indicators present
  - evidence: ptrace
- **xor-single** (high): Single-byte / repeating-key XOR
  - evidence: signal transform_xor=True
  - evidence: signal xor_loop=True
- **anti-debugging** (high): Anti-debugging indicators
  - evidence: hypothesis anti-debugging
  - evidence: imports ['ptrace']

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
- Evidence: .rodata+0x10 len=43 H=4.94; stack-array@0x1204 len=8 H=None
- Expected: decoded flag candidates with exact transform chain
- If it fails: reconstruct the transform from decompiled code and use the Pipeline API / Z3

**3. Z3 bit-vector model (template generated for review)** _(module constraints, outcome: pending)_
- Discovered: arithmetic/bitwise-heavy validation (xor_loop)
- Why it matters: when each input byte is mixed with others, a constraint solver recovers the input faster than manual inversion
- Evidence: main: mul/div=0 xor=1 cmp=4; register_tm_clones: mul/div=0 xor=0 cmp=1; frame_dummy: mul/div=0 xor=0 cmp=0
- Expected: a model that satisfies all transcribed constraints
- If it fails: check sign/overflow semantics (use wider bit-vectors), split constraints, or use angr

**4. angr explore(find=success, avoid=failure) with symbolic stdin** _(module symbolic_analysis, outcome: skipped)_
- Discovered: success branch refs ['0x1258'], failure refs []
- Why it matters: a single success path guarded by input-dependent branches is the textbook angr case
- Evidence: 8 functions; input via stdin; length from strlen compare: 20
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
| transformations | ok | 0.23 |  |
| constraints | ok |  |  |
| symbolic_analysis | ok |  |  |
| resource_extraction | ok |  |  |
| flag_detection | ok |  |  |

## 11. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t11_antidebug
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t11_antidebug
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t11_antidebug
checksec --output=json --file=/home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t11_antidebug
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t11_antidebug
```

## 12. Manual next steps

1. Edit constraints/z3_template.py (or spec_template.yaml) with the equations from the decompiled check, then run it. The tool will not invent equations it did not see.
2. Symbolic execution looks appropriate: review and run /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t11_antidebug/practice_solvers/angr_solve.py (or re-run with --symbolic).
3. Read main @ 0x1179 (score 39.5: references success message; references flag-like string; reads input: __isoc23_scanf). Ghidra: press G, enter 0x1179. r2: `s 0x1179; pdf`.
4. Read register_tm_clones @ 0x10f0 (score 0.22: bit shifts/rotations; (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x10f0. r2: `s 0x10f0; pdf`.
5. Read frame_dummy @ 0x1170 (score 0.06: 1 loop(s); (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x1170. r2: `s 0x1170; pdf`.
6. Ghidra results unavailable – open the binary in the Ghidra GUI or run with --deep.
7. [anti-debugging] Locate the check (xref to ptrace/IsDebuggerPresent) and note what it changes – some challenges alter the KEY when a debugger is detected
8. [anti-debugging] Study statically, or in the sandbox patch the conditional jump on a COPY
9. [xor-single] Find the key (immediate in the loop, or derive from known prefix 'flag{' ^ ciphertext)
10. [xor-single] Check key length by looking for i % N in the loop
11. [anti-debugging] Locate the check; note if it alters keys instead of exiting; patch a copy or analyse statically

## 13. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
