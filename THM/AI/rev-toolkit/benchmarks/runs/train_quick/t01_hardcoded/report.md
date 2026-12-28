# Reverse engineering report: `t01_hardcoded`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=a100dc00a351a1432cbf9bbfcec837b477597e1f, for GNU/Linux 3.2.0, not stripped |
| Format | elf |
| Size | 16208 |
| SHA-256 | 24061de45acad6de02597bb8fbc8729c690be42443ff3aeeeac6a4ee6b5ad251 |
| MD5 | dacb49f5f5c18408dd3b07cad04517e6 |
| Architecture | x86_64 64-bit little |
| Entry point | 0x1090 |
| main() | 0x1179 |
| Language/compiler | c / GCC: (Debian 15.3.0-2) 15.3.0 |
| Stripped | False |
| Static | False |
| Entropy | 1.6691 |
| Suspected category | basic |
| Analysis time | 0.26 s (quick mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| high | unverified | `flag{h4rdc0ded_str1ngs_ar3_e4sy}` | referenced@0x2018 | transformation search (+ string extraction (ascii)) | 0x2018 / 0x2018 | repeating xor key=0000 (b'\x00\x00') derived from known prefix b'flag{' |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Password comparison via libc compare | basic | 4.0 | low | imports ['strcmp']; string 'Password: ' |
| Single-byte / repeating-key XOR | encoding | 4.0 | low | signal transform_xor=True |

## 4. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `main` | 0x1179 | 57.0 | references success message; references failure message; references flag-like string; references prompt/password string |
| 2 | `register_tm_clones` | 0x10f0 | 0.22 | bit shifts/rotations; (down-weighted: runtime/CRT name) |
| 3 | `frame_dummy` | 0x1170 | 0.06 | 1 loop(s); (down-weighted: runtime/CRT name) |

## 5. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x2008 | 0x2008 | .rodata | `Password: ` | main |
| 0x2018 | 0x2018 | .rodata | `flag{h4rdc0ded_str1ngs_ar3_e4sy}` | main |
| 0x2039 | 0x2039 | .rodata | `Correct! Well done.` | main |
| 0x204d | 0x204d | .rodata | `Wrong password.` | main |

## 6. Relevant constants (with origin)

- `.rodata+0x8` (bytes, 12 bytes, VA 0x2008): `50617373776f72643a20000a`
- `.rodata+0x18` (bytes, 68 bytes, VA 0x2018): `666c61677b6834726463306465645f737472316e67735f6172335f653473797d…`
- `referenced@0x2013` (bytes, 5 bytes, VA 0x2013): `0a00000000`
- `referenced@0x2008` (bytes, 11 bytes, VA 0x2008): `50617373776f72643a2000`
- `referenced@0x2008` (bytes, 10 bytes, VA 0x2008): `50617373776f72643a20`
- `referenced@0x2018` (bytes, 33 bytes, VA 0x2018): `666c61677b6834726463306465645f737472316e67735f6172335f653473797d…`
- `referenced@0x2018` (bytes, 32 bytes, VA 0x2018): `666c61677b6834726463306465645f737472316e67735f6172335f653473797d`
- `referenced@0x2039` (bytes, 20 bytes, VA 0x2039): `436f7272656374212057656c6c20646f6e652e00`
- `referenced@0x2039` (bytes, 19 bytes, VA 0x2039): `436f7272656374212057656c6c20646f6e652e`
- `referenced@0x2039` (bytes, 35 bytes, VA 0x2039): `436f7272656374212057656c6c20646f6e652e0057726f6e672070617373776f…`
- `referenced@0x204d` (bytes, 170 bytes, VA 0x204d): `57726f6e672070617373776f72642e00000000011b033b2c00000004000000c0…`
- `referenced@0x204d` (bytes, 15 bytes, VA 0x204d): `57726f6e672070617373776f72642e`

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
| .note.gnu.build-id | 0x350 | 0x350 | 36 | R-- | 3.864 |
| .interp | 0x374 | 0x374 | 28 | R-- | 3.941 |
| .gnu.hash | 0x390 | 0x390 | 40 | R-- | 2.521 |
| .dynsym | 0x3b8 | 0x3b8 | 288 | R-- | 0.763 |
| .dynstr | 0x4d8 | 0x4d8 | 175 | R-- | 4.65 |
| .gnu.version | 0x588 | 0x588 | 24 | R-- | 1.099 |
| .gnu.version_r | 0x5a0 | 0x5a0 | 48 | R-- | 2.302 |
| .rela.dyn | 0x5d0 | 0x5d0 | 216 | R-- | 1.395 |
| .rela.plt | 0x6a8 | 0x6a8 | 120 | R-- | 1.077 |
| .init | 0x1000 | 0x1000 | 23 | R-X | 3.915 |
| .plt | 0x1020 | 0x1020 | 96 | R-X | 3.334 |
| .plt.got | 0x1080 | 0x1080 | 8 | R-X | 2.75 |
| .text | 0x1090 | 0x1090 | 389 | R-X | 5.194 |
| .fini | 0x1218 | 0x1218 | 9 | R-X | 2.503 |
| .rodata | 0x2000 | 0x2000 | 93 | R-- | 4.575 |
| .eh_frame_hdr | 0x2060 | 0x2060 | 44 | R-- | 3.163 |
| .eh_frame | 0x2090 | 0x2090 | 172 | R-- | 3.623 |
| .note.gnu.property | 0x2140 | 0x2140 | 32 | R-- | 2.055 |
| .note.ABI-tag | 0x2160 | 0x2160 | 32 | R-- | 1.561 |
| .init_array | 0x3dd0 | 0x2dd0 | 8 | RW- | 1.061 |
| .fini_array | 0x3dd8 | 0x2dd8 | 8 | RW- | 1.061 |
| .dynamic | 0x3de0 | 0x2de0 | 480 | RW- | 1.445 |
| .got | 0x3fc0 | 0x2fc0 | 40 | RW- | -0.0 |
| .got.plt | 0x3fe8 | 0x2fe8 | 64 | RW- | 1.187 |
| .data | 0x4028 | 0x3028 | 16 | RW- | 0.669 |
| .bss | 0x4040 | 0x3038 | 16 | RW- | 0.0 |
| .comment | 0x0 | 0x3038 | 30 | --- | 4.148 |
| .symtab | 0x0 | 0x3058 | 984 | --- | 1.759 |
| .strtab | 0x0 | 0x3430 | 577 | --- | 4.939 |
| .shstrtab | 0x0 | 0x3671 | 282 | --- | 4.263 |

## 8. Hypotheses

- **password-compare** (low): Password comparison via libc compare
  - evidence: imports ['strcmp']
  - evidence: string 'Password: '
- **xor-single** (low): Single-byte / repeating-key XOR
  - evidence: signal transform_xor=True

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
- Evidence: .rodata+0x8 len=12 H=3.42; .rodata+0x18 len=68 H=4.57
- Expected: decoded flag candidates with exact transform chain
- If it fails: reconstruct the transform from decompiled code and use the Pipeline API / Z3

**3. angr explore(find=success, avoid=failure) with symbolic stdin** _(module symbolic_analysis, outcome: skipped)_
- Discovered: success branch refs ['0x11ee'], failure refs ['0x11ff']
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
| transformations | ok | 0.12 |  |
| constraints | ok |  |  |
| symbolic_analysis | ok |  |  |
| resource_extraction | ok |  |  |
| flag_detection | ok |  |  |

## 11. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t01_hardcoded
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t01_hardcoded
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t01_hardcoded
checksec --output=json --file=/home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t01_hardcoded
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t01_hardcoded
```

## 12. Manual next steps

1. Symbolic execution looks appropriate: review and run /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t01_hardcoded/practice_solvers/angr_solve.py (or re-run with --symbolic).
2. Read main @ 0x1179 (score 57.0: references success message; references failure message; references flag-like string). Ghidra: press G, enter 0x1179. r2: `s 0x1179; pdf`.
3. Read register_tm_clones @ 0x10f0 (score 0.22: bit shifts/rotations; (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x10f0. r2: `s 0x10f0; pdf`.
4. Read frame_dummy @ 0x1170 (score 0.06: 1 loop(s); (down-weighted: runtime/CRT name)). Ghidra: press G, enter 0x1170. r2: `s 0x1170; pdf`.
5. Ghidra results unavailable – open the binary in the Ghidra GUI or run with --deep.
6. [password-compare] Find callers of the compare function (imports.csv / cross_references.json)
7. [password-compare] Determine what the second argument is built from (constant, decoded buffer, computed)
8. [xor-single] Find the key (immediate in the loop, or derive from known prefix 'flag{' ^ ciphertext)
9. [xor-single] Check key length by looking for i % N in the loop

## 13. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
