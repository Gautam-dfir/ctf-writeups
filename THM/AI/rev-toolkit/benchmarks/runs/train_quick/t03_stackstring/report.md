# Reverse engineering report: `t03_stackstring`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=b7faadb118e9ea65faebd637fec5b0613afa8bd4, for GNU/Linux 3.2.0, not stripped |
| Format | elf |
| Size | 16120 |
| SHA-256 | f31fd877935507c1b69ecea9c748185240a116ce8a752e3a1719b8caab93da50 |
| MD5 | dd92f1e4dd5ff173195550d98edb1627 |
| Architecture | x86_64 64-bit little |
| Entry point | 0x1080 |
| main() | 0x1169 |
| Language/compiler | c / GCC: (Debian 15.3.0-2) 15.3.0 |
| Stripped | False |
| Static | False |
| Entropy | 1.6532 |
| Suspected category | basic |
| Analysis time | 0.26 s (quick mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| medium | unverified | `flag{st4ck_str1ngs}` | stack-string@0x1171 | stack string reconstruction | - / 0x1171 | stack-assembly |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Stack-constructed strings | basic | 4.0 | low | signal stack_strings=True |
| Password comparison via libc compare | basic | 3.0 | low | imports ['memcmp'] |

## 4. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `main` | 0x1169 | 51.0 | references success message; references failure message; references prompt/password string; calls compare function(s): memcmp |
| 2 | `register_tm_clones` | 0x10e0 | 0.22 | bit shifts/rotations; (down-weighted: runtime/CRT name) |
| 3 | `frame_dummy` | 0x1160 | 0.06 | 1 loop(s); (down-weighted: runtime/CRT name) |

## 5. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x2004 | 0x2004 | .rodata | `Key: ` | main |
| 0x200f | 0x200f | .rodata | `Access granted` | main |
| 0x201e | 0x201e | .rodata | `Access denied` | main |

**Stack strings (rebuilt from mov-immediate sequences):**

- 0x1171: `flag{st4ck_str1ngs}`

## 6. Relevant constants (with origin)

- `.rodata+0x0` (bytes, 43 bytes, VA 0x2000): `010002004b65793a20002536337300416363657373206772616e746564004163…`
- `referenced@0x2004` (bytes, 6 bytes, VA 0x2004): `4b65793a2000`
- `referenced@0x2004` (bytes, 45 bytes, VA 0x2004): `4b65793a20002536337300416363657373206772616e74656400416363657373…`
- `referenced@0x200a` (bytes, 5 bytes, VA 0x200a): `2536337300`
- `referenced@0x200a` (bytes, 39 bytes, VA 0x200a): `2536337300416363657373206772616e746564004163636573732064656e6965…`
- `referenced@0x200f` (bytes, 15 bytes, VA 0x200f): `416363657373206772616e74656400`
- `referenced@0x200f` (bytes, 14 bytes, VA 0x200f): `416363657373206772616e746564`
- `referenced@0x200f` (bytes, 34 bytes, VA 0x200f): `416363657373206772616e746564004163636573732064656e69656400011b03…`
- `referenced@0x201e` (bytes, 161 bytes, VA 0x201e): `4163636573732064656e69656400011b033b2800000004000000f4efffff7400…`
- `referenced@0x201e` (bytes, 13 bytes, VA 0x201e): `4163636573732064656e696564`
- `referenced@0x201e` (bytes, 19 bytes, VA 0x201e): `4163636573732064656e69656400011b033b28`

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
| .note.gnu.build-id | 0x350 | 0x350 | 36 | R-- | 4.115 |
| .interp | 0x374 | 0x374 | 28 | R-- | 3.941 |
| .gnu.hash | 0x390 | 0x390 | 36 | R-- | 1.72 |
| .dynsym | 0x3b8 | 0x3b8 | 240 | R-- | 0.629 |
| .dynstr | 0x4a8 | 0x4a8 | 181 | R-- | 4.722 |
| .gnu.version | 0x55e | 0x55e | 20 | R-- | 1.257 |
| .gnu.version_r | 0x578 | 0x578 | 64 | R-- | 2.474 |
| .rela.dyn | 0x5b8 | 0x5b8 | 192 | R-- | 1.395 |
| .rela.plt | 0x678 | 0x678 | 96 | R-- | 1.069 |
| .init | 0x1000 | 0x1000 | 23 | R-X | 3.915 |
| .plt | 0x1020 | 0x1020 | 80 | R-X | 3.292 |
| .plt.got | 0x1070 | 0x1070 | 8 | R-X | 2.75 |
| .text | 0x1080 | 0x1080 | 435 | R-X | 5.468 |
| .fini | 0x1234 | 0x1234 | 9 | R-X | 2.503 |
| .rodata | 0x2000 | 0x2000 | 44 | R-- | 4.002 |
| .eh_frame_hdr | 0x202c | 0x202c | 44 | R-- | 3.117 |
| .eh_frame | 0x2058 | 0x2058 | 172 | R-- | 3.605 |
| .note.gnu.property | 0x2108 | 0x2108 | 32 | R-- | 2.055 |
| .note.ABI-tag | 0x2128 | 0x2128 | 32 | R-- | 1.561 |
| .init_array | 0x3dd0 | 0x2dd0 | 8 | RW- | 1.061 |
| .fini_array | 0x3dd8 | 0x2dd8 | 8 | RW- | 1.061 |
| .dynamic | 0x3de0 | 0x2de0 | 480 | RW- | 1.456 |
| .got | 0x3fc0 | 0x2fc0 | 40 | RW- | -0.0 |
| .got.plt | 0x3fe8 | 0x2fe8 | 56 | RW- | 1.127 |
| .data | 0x4020 | 0x3020 | 16 | RW- | 0.669 |
| .bss | 0x4030 | 0x3030 | 8 | RW- | 0.0 |
| .comment | 0x0 | 0x3030 | 30 | --- | 4.148 |
| .symtab | 0x0 | 0x3050 | 936 | --- | 1.731 |
| .strtab | 0x0 | 0x33f8 | 549 | --- | 4.929 |
| .shstrtab | 0x0 | 0x361d | 282 | --- | 4.263 |

## 8. Hypotheses

- **stack-strings** (low): Stack-constructed strings
  - evidence: signal stack_strings=True
- **password-compare** (low): Password comparison via libc compare
  - evidence: imports ['memcmp']

## 9. Investigation methodology (decision log)

**1. activate elf_analysis** _(module elf_analysis, outcome: pending)_
- Discovered: ELF header (\x7fELF)
- Why it matters: ELF structure gives architecture, linking, symbols, imports and protections
- Evidence: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, Bu
- Expected: sections, imports (PLT map), protections, compiler & language indicators
- If it fails: use readelf -a / LIEF manually if pyelftools cannot parse a malformed header

**2. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets** _(module transformations, outcome: pending)_
- Discovered: 1 candidate byte arrays/constants in data sections
- Why it matters: encoded flags are usually stored as a byte array that the check transforms (xor/add/rol/base64) before comparing
- Evidence: .rodata+0x0 len=43 H=4.03
- Expected: decoded flag candidates with exact transform chain
- If it fails: reconstruct the transform from decompiled code and use the Pipeline API / Z3

**3. angr explore(find=success, avoid=failure) with symbolic stdin** _(module symbolic_analysis, outcome: skipped)_
- Discovered: success branch refs ['0x120c'], failure refs ['0x121d']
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
| transformations | ok | 0.11 |  |
| constraints | ok |  |  |
| symbolic_analysis | ok |  |  |
| resource_extraction | ok |  |  |
| flag_detection | ok |  |  |

## 11. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t03_stackstring
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t03_stackstring
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t03_stackstring
checksec --output=json --file=/home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t03_stackstring
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t03_stackstring
```

## 12. Manual next steps

1. Symbolic execution looks appropriate: review and run /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t03_stackstring/practice_solvers/angr_solve.py (or re-run with --symbolic).
2. Read main @ 0x1169 (score 51.0: references success message; references failure message; references prompt/password string). Ghidra: press G, enter 0x1169. r2: `s 0x1169; pdf`.
3. Read register_tm_clones @ 0x10e0 (score 0.22: bit shifts/rotations; (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x10e0. r2: `s 0x10e0; pdf`.
4. Read frame_dummy @ 0x1160 (score 0.06: 1 loop(s); (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x1160. r2: `s 0x1160; pdf`.
5. Ghidra results unavailable – open the binary in the Ghidra GUI or run with --deep.
6. [stack-strings] Concatenate mov-immediate writes in stack-offset order (little-endian immediates)
7. [password-compare] Find callers of the compare function (imports.csv / cross_references.json)
8. [password-compare] Determine what the second argument is built from (constant, decoded buffer, computed)

## 13. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
