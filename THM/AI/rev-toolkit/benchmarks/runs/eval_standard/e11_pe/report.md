# Reverse engineering report: `e11_pe.exe`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | PE32+ executable for MS Windows 5.02 (console), x86-64, 18 sections |
| Format | pe |
| Size | 445893 |
| SHA-256 | a5bef06e55a320925ae9c612d51c60db5d04d859058d7ae61ce70ac3b6fae151 |
| MD5 | 4d8e75ebd4c537b61f7c1526bb820102 |
| Architecture | x86_64 64-bit little |
| Entry point | 0x140001440 |
| main() | 0x140001490 |
| Language/compiler | c/c++ (mingw-gcc) |
| Stripped | True |
| Entropy | 5.9594 |
| Suspected category | basic |
| Analysis time | 18.66 s (standard mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| medium | unverified | `flag{w1nd0ws_p3_add}` | referenced@0x140013000 | transformation search | 0x10c00 / 0x140013000 | sub 0x31 (encoded with add 0x31) |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Character-by-character validation | basic | 6.0 | high | signal char_checks=True; signal many_printable_cmps=True |
| Custom VM / bytecode interpreter | advanced | 5.0 | medium | signal vm_dispatch=True; hypothesis vm-interpreter |
| Password comparison via libc compare | basic | 4.0 | low | imports ['strncmp']; string 'Serial: ' |
| ASCII arithmetic (add/sub constants per character) | basic | 4.0 | low | signal transform_add=True; signal char_checks=True |
| Modular arithmetic per character | algorithm | 4.0 | low | signal arith_heavy=True; signal has_mod=True |
| Control-flow flattening / OLLVM | advanced | 4.0 | low | signal cff_suspected=True |
| Linear equations / matrix transformation | algorithm | 3.5 | low | signal arith_heavy=True; signal many_printable_cmps=True |
| Anti-debugging indicators | advanced | 3.0 | medium | hypothesis anti-debugging |
| Stripped binary | advanced | 1.0 | low | stripped=True |

## 4. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `sub_14000d020` | 0x14000d020 | 24.6 | 7 byte-vs-constant compares (char-by-char check); 6 xor operations; bit shifts/rotations; 150 loop(s) |
| 2 | `sub_140002c50` | 0x140002c50 | 22.2 | 10 byte-vs-constant compares (char-by-char check); 3 xor operations; bit shifts/rotations; 407 loop(s) |
| 3 | `sub_14000f3c0` | 0x14000f3c0 | 21.2 | 5 byte-vs-constant compares (char-by-char check); 2 xor operations; bit shifts/rotations; 92 loop(s) |
| 4 | `sub_140009980` | 0x140009980 | 20.2 | 3 byte-vs-constant compares (char-by-char check); 2 xor operations; bit shifts/rotations; 133 loop(s) |
| 5 | `sub_140008b60` | 0x140008b60 | 19.1 | 5 byte-vs-constant compares (char-by-char check); bit shifts/rotations; 71 loop(s); dispatch-loop shape (switch inside loop) - possible VM |
| 6 | `sub_140001490` | 0x140001490 | 17.5 | references failure message; references prompt/password string; 6 loop(s) |
| 7 | `sub_140001870` | 0x140001870 | 16.5 | references failure message; references prompt/password string; 3 loop(s) |
| 8 | `sub_14000ffc0` | 0x14000ffc0 | 15.9 | 6 byte-vs-constant compares (char-by-char check); bit shifts/rotations; 22 loop(s) |
| 9 | `sub_1400086a0` | 0x1400086a0 | 14.0 | 1 byte-vs-constant compares (char-by-char check); bit shifts/rotations; 31 loop(s) |
| 10 | `sub_1400074b0` | 0x1400074b0 | 13.5 | 13 compares against printable constants; bit shifts/rotations; 56 loop(s); dispatch-loop shape (switch inside loop) - possible VM |
| 11 | `sub_140001650` | 0x140001650 | 6.5 | 8 loop(s); dispatch-loop shape (switch inside loop) - possible VM |
| 12 | `sub_140001db0` | 0x140001db0 | 6.5 | 23 loop(s); dispatch-loop shape (switch inside loop) - possible VM |
| 13 | `sub_140002120` | 0x140002120 | 6.5 | 13 loop(s); dispatch-loop shape (switch inside loop) - possible VM |
| 14 | `sub_14000bb00` | 0x14000bb00 | 6.5 | 5 loop(s); dispatch-loop shape (switch inside loop) - possible VM |
| 15 | `sub_140006960` | 0x140006960 | 6.0 | 4 loop(s); dispatch-loop shape (switch inside loop) - possible VM |

Decompiled output: 17 file(s) in `decompiled/` – e.g. `_FindPESectionByName_140002450.c`, `__gdtoa_140009980.c`, `__gethex_D2A_14000f3c0.c`, `__hexnan_D2A_14000ffc0.c`, `__mingw_pformat_140008b60.c`, `__mingw_setusermatherr_140001db0.c`

## 5. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x10c14 | 0x140013014 | .rdata | `Serial: ` | sub_140001490 |
| 0x10c22 | 0x140013022 | .rdata | `Bad serial` | sub_140001490 |
| 0x10c2d | 0x14001302d | .rdata | `Good serial` | sub_140001490 |
| 0x10de0 | 0x1400131e0 | .rdata | `Mingw-w64 runtime failure:` | sub_140001810 |
| 0x10e20 | 0x140013220 | .rdata | `  VirtualQuery failed for %d bytes at address %p` | sub_140001870 |
| 0x10e58 | 0x140013258 | .rdata | `  VirtualProtect failed with code 0x%x` | sub_140001870 |
| 0x1345a | 0x14001845a | .idata | `EnterCriticalSection` | - |
| 0x1480c | 0x14001c00c | /19 | `<GNU C23 15-win32 -m64 -masm=att -mtune=generic -march=x86-64 -g -O2 -fno-builti` | - |
| 0x1499d | 0x14001c19d | /19 | `ExceptionFlags` | - |
| 0x14a99 | 0x14001c299 | /19 | `ContextFlags` | - |
| 0x14b18 | 0x14001c318 | /19 | `EFlags` | - |
| 0x14c8a | 0x14001c48a | /19 | `DebugControl` | - |
| 0x14eca | 0x14001c6ca | /19 | `B	_invalid_parameter_handler` | - |
| 0x15457 | 0x14001cc57 | /19 | `2JOB_OBJECT_NET_RATE_CONTROL_FLAGS` | - |
| 0x154ff | 0x14001ccff | /19 | `JOB_OBJECT_NET_RATE_CONTROL_VALID_FLAGS` | - |
| 0x16042 | 0x14001d842 | /19 | `_flag` | - |
| 0x1639f | 0x14001db9f | /19 | `_MINGW_INSTALL_DEBUG_MATHERR` | - |
| 0x166ae | 0x14001deae | /19 | `_set_invalid_parameter_handler` | - |
| 0x1686e | 0x14001e06e | /19 | `5check_managed_app` | - |
| 0x16e32 | 0x14001e632 | /19 | `9WinMainCRTStartup` | - |
| 0x16eb8 | 0x14001e6b8 | /19 | `:__mingw_invalidParameterHandler` | - |
| 0x170a6 | 0x14001e8a6 | /19 | `GNU C23 15-win32 -m64 -masm=att -mtune=generic -march=x86-64 -g -O2 -fno-builtin` | - |
| 0x17234 | 0x14001ea34 | /19 | `JOB_OBJECT_NET_RATE_CONTROL_FLAGS` | - |
| 0x172db | 0x14001eadb | /19 | `JOB_OBJECT_NET_RATE_CONTROL_VALID_FLAGS` | - |
| 0x1772c | 0x14001ef2c | /19 | `GNU C23 15-win32 -m64 -masm=att -mtune=generic -march=x86-64 -g -O2 -fno-builtin` | - |
| 0x1789e | 0x14001f09e | /19 | `JOB_OBJECT_NET_RATE_CONTROL_FLAGS` | - |
| 0x17945 | 0x14001f145 | /19 | `JOB_OBJECT_NET_RATE_CONTROL_VALID_FLAGS` | - |
| 0x17d53 | 0x14001f553 | /19 | `GNU C23 15-win32 -m64 -masm=att -mtune=generic -march=x86-64 -g -O2 -fno-builtin` | - |
| 0x17df2 | 0x14001f5f2 | /19 | `GNU C23 15-win32 -m64 -masm=att -mtune=generic -march=x86-64 -g -O2 -fno-builtin` | - |
| 0x17f98 | 0x14001f798 | /19 | `GNU C23 15-win32 -m64 -masm=att -mtune=generic -march=x86-64 -g -O2 -fno-builtin` | - |
| 0x18034 | 0x14001f834 | /19 | `GNU C23 15-win32 -m64 -masm=att -mtune=generic -march=x86-64 -g -O2 -fno-builtin` | - |
| 0x1816a | 0x14001f96a | /19 | `WINBOOL` | - |
| 0x18245 | 0x14001fa45 | /19 | `JOB_OBJECT_NET_RATE_CONTROL_FLAGS` | - |
| 0x182ed | 0x14001faed | /19 | `	JOB_OBJECT_NET_RATE_CONTROL_VALID_FLAGS` | - |
| 0x1880b | 0x14002000b | /19 | `GNU C23 15-win32 -m64 -masm=att -mtune=generic -march=x86-64 -g -O2 -fno-builtin` | - |
| 0x188a7 | 0x1400200a7 | /19 | `GNU C23 15-win32 -m64 -masm=att -mtune=generic -march=x86-64 -g -O2 -fno-builtin` | - |
| 0x18a57 | 0x140020257 | /19 | `GNU C23 15-win32 -m64 -masm=att -mtune=generic -march=x86-64 -g -O2 -fno-builtin` | - |
| 0x18c32 | 0x140020432 | /19 | `_flag` | - |
| 0x18da2 | 0x1400205a2 | /19 | `GNU C23 15-win32 -m64 -masm=att -mtune=generic -march=x86-64 -g -O2 -fno-builtin` | - |
| 0x18e4a | 0x14002064a | /19 | `GNU C23 15-win32 -m64 -masm=att -mtune=generic -march=x86-64 -g -O2 -fno-builtin` | - |

## 6. Relevant constants (with origin)

- `.data+0x10` (bytes, 8 bytes, VA 0x140012010): `ffffffffffffffff`
- `.data+0x50` (bytes, 13 bytes, VA 0x140012050): `180000006bffffff6800000001`
- `.data+0x70` (bytes, 13 bytes, VA 0x140012070): `40000000c3bfffffc03f000001`
- `.data+0x90` (bytes, 13 bytes, VA 0x140012090): `40000000c3bfffffc03f000001`
- `.data+0xd7` (bytes, 13 bytes, VA 0x1400120d7): `800000ff7f0000c07f0000f87f`
- `.data+0xf0` (bytes, 37 bytes, VA 0x1400120f0): `ffffffffffffffffffffffffffffff7fe138014001000000e538014001000000…`
- `.data+0x120` (bytes, 45 bytes, VA 0x140012120): `ed38014001000000f638014001000000ff380140010000000839014001000000…`
- `.data+0x1b0` (bytes, 10 bytes, VA 0x1400121b0): `10111213141516171819`
- `.data+0x2c0` (bytes, 37 bytes, VA 0x1400122c0): `e008014001000000700801400100000040090140010000005009014001000000…`
- `.rdata+0x0` (bytes, 56 bytes, VA 0x140013000): `979d9298aca8629f9561a8a490a16490929595ae53657269616c3a2000253739…`
- `.rdata+0x61` (bytes, 20 bytes, VA 0x140013061): `9001400100000008900140010000007c70014001`
- `.rdata+0xe0` (bytes, 68 bytes, VA 0x1400130e0): `4f766572666c6f772072616e6765206572726f7220284f564552464c4f572900…`
- `.rdata+0x150` (bytes, 67 bytes, VA 0x140013150): `54686520726573756c7420697320746f6f20736d616c6c20746f206265207265…`
- `.rdata+0x198` (bytes, 99 bytes, VA 0x140013198): `5f6d61746865727228293a20257320696e2025732825672c2025672920202872…`
- `.rdata+0x200` (bytes, 80 bytes, VA 0x140013200): `4164647265737320257020686173206e6f20696d6167652d73656374696f6e00…`

## 7. Binary structure & protections

| Protection | Value |
|---|---|
| ASLR (DYNAMIC_BASE) | True |
| High entropy VA | True |
| DEP (NX_COMPAT) | True |
| CFG | False |
| SafeSEH / NO_SEH | SEH allowed |
| TLS callbacks | ['0x140001680', '0x140001660'] |
| .NET (CLR header) | False |
| Stripped | True |

_For reversing, Stripped/Static/Debug-info/TLS-callbacks matter; NX, canary, RELRO, CFG are exploitation mitigations and can be ignored when reconstructing validation logic._

**Anomalies:**

- TLS callbacks present: ['0x140001680', '0x140001660']
- overlay of 56773 bytes at 0x5f000

| Section | VA | Offset | Size | Perm | Entropy |
|---|---|---|---|---|---|
| .text | 0x140001000 | 0x600 | 66048 | R-X | 6.154 |
| .data | 0x140012000 | 0x10800 | 1024 | RW- | 1.581 |
| .rdata | 0x140013000 | 0x10c00 | 6144 | R-- | 4.543 |
| .pdata | 0x140015000 | 0x12400 | 1536 | R-- | 4.622 |
| .xdata | 0x140016000 | 0x12a00 | 1536 | R-- | 4.162 |
| .bss | 0x140017000 | 0x0 | 0 | RW- | 0.0 |
| .idata | 0x140018000 | 0x13000 | 2560 | R-- | 3.825 |
| .tls | 0x140019000 | 0x13a00 | 512 | RW- | -0.0 |
| .reloc | 0x14001a000 | 0x13c00 | 512 | R-- | 2.02 |
| /4 | 0x14001b000 | 0x13e00 | 2560 | R-- | 1.888 |
| /19 | 0x14001c000 | 0x14800 | 120320 | R-- | 5.734 |
| /31 | 0x14003a000 | 0x31e00 | 20992 | R-- | 4.831 |
| /45 | 0x140040000 | 0x37000 | 61440 | R-- | 5.012 |
| /57 | 0x14004f000 | 0x46000 | 8192 | R-- | 4.445 |
| /70 | 0x140051000 | 0x48000 | 1024 | R-- | 4.771 |
| /81 | 0x140052000 | 0x48400 | 8704 | R-- | 4.674 |
| /97 | 0x140055000 | 0x4a600 | 80896 | R-- | 5.9 |
| /113 | 0x140069000 | 0x5e200 | 3584 | R-- | 5.526 |

## 8. Hypotheses

- **anti-debugging** (low): Anti-debugging / anti-analysis indicators present
  - evidence: TLS callbacks ['0x140001680', '0x140001660']
- **vm-interpreter** (medium): Custom virtual machine / bytecode interpreter suspected
  - evidence: sub_14000d020: dispatch on eax with 14 opcode values, 1 jump table(s), 150 loop(s)
  - evidence: sub_140002c50: dispatch on eax with 5 opcode values, 3 jump table(s), 407 loop(s)
  - evidence: sub_14000f3c0: dispatch on eax with 4 opcode values, 0 jump table(s), 92 loop(s)
  - evidence: sub_140009980: dispatch on mem with 4 opcode values, 0 jump table(s), 133 loop(s)
  - evidence: sub_140008b60: dispatch on r11d with 4 opcode values, 1 jump table(s), 71 loop(s)
- **char-by-char** (high): Character-by-character validation
  - evidence: signal char_checks=True
  - evidence: signal many_printable_cmps=True
- **vm-interpreter** (medium): Custom VM / bytecode interpreter
  - evidence: signal vm_dispatch=True
  - evidence: hypothesis vm-interpreter
- **password-compare** (low): Password comparison via libc compare
  - evidence: imports ['strncmp']
  - evidence: string 'Serial: '
- **ascii-arithmetic** (low): ASCII arithmetic (add/sub constants per character)
  - evidence: signal transform_add=True
  - evidence: signal char_checks=True
- **modular-arithmetic** (low): Modular arithmetic per character
  - evidence: signal arith_heavy=True
  - evidence: signal has_mod=True
- **control-flow-flattening** (low): Control-flow flattening / OLLVM
  - evidence: signal cff_suspected=True
- **linear-equations** (low): Linear equations / matrix transformation
  - evidence: signal arith_heavy=True
  - evidence: signal many_printable_cmps=True
- **anti-debugging** (medium): Anti-debugging indicators
  - evidence: hypothesis anti-debugging

## 9. Investigation methodology (decision log)

**1. activate pe_analysis** _(module pe_analysis, outcome: pending)_
- Discovered: PE header (MZ/PE\0\0)
- Why it matters: PE headers give imports (IAT), sections, CLR (.NET) presence, TLS callbacks, overlay
- Evidence: PE32+ executable for MS Windows 5.02 (console), x86-64, 18 sections
- Expected: PE structure and protections
- If it fails: objdump -x / rabin2 -I if pefile fails

**2. function discovery via entry point/__libc_start_main + call targets, rank by string xrefs and compare/input imports** _(module static_analysis, outcome: pending)_
- Discovered: no .symtab (stripped)
- Why it matters: function names are gone, so the validation routine must be located by behaviour rather than by name
- Evidence: PE32+ executable for MS Windows 5.02 (console), x86-64, 18 sections
- Expected: main() address and a ranked list of candidate validation functions
- If it fails: Ghidra auto-analysis + manual xref from success string

**3. Ghidra headless auto-analysis + decompile main and top-ranked functions** _(module ghidra, outcome: ok)_
- Discovered: native x86_64 code, 133 functions, top candidates ['sub_14000d020', 'sub_140002c50', 'sub_14000f3c0']
- Why it matters: pseudocode of the candidate functions is the fastest way to reconstruct the validation algorithm
- Evidence: sub_14000d020 score=24.6; sub_140002c50 score=22.2; sub_14000f3c0 score=21.2; sub_140009980 score=20.2
- Expected: decompiled/*.c for prioritised functions, string xrefs, imports
- If it fails: r2 pdf / capstone disassembly in disassembly/; open the GUI manually

**4. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets** _(module transformations, outcome: pending)_
- Discovered: 81 candidate byte arrays/constants in data sections
- Why it matters: encoded flags are usually stored as a byte array that the check transforms (xor/add/rol/base64) before comparing
- Evidence: .data+0x10 len=8 H=-0.0; .data+0x50 len=13 H=2.14; .data+0x70 len=13 H=2.65; .data+0x90 len=13 H=2.65; .data+0xd7 len=13 H=2.14
- Expected: decoded flag candidates with exact transform chain
- If it fails: reconstruct the transform from decompiled code and use the Pipeline API / Z3

**5. Z3 bit-vector model (template generated for review)** _(module constraints, outcome: pending)_
- Discovered: arithmetic/bitwise-heavy validation (arith_heavy, xor_loop, shift_rot)
- Why it matters: when each input byte is mixed with others, a constraint solver recovers the input faster than manual inversion
- Evidence: sub_14000d020: mul/div=0 xor=6 cmp=190; sub_140002c50: mul/div=0 xor=3 cmp=553; sub_14000f3c0: mul/div=0 xor=2 cmp=121
- Expected: a model that satisfies all transcribed constraints
- If it fails: check sign/overflow semantics (use wider bit-vectors), split constraints, or use angr

## 10. Module status

| Module | State | Time (s) | Note |
|---|---|---|---|
| identification | ok | 0.02 |  |
| pe_analysis | ok | 0.03 |  |
| packing_detection | ok |  |  |
| strings | ok | 0.05 |  |
| decode_strings | ok | 0.01 |  |
| data_blobs | ok |  |  |
| stack_strings | ok | 0.1 |  |
| static_capstone | ok | 0.16 |  |
| radare2 | ok | 0.42 | 167 functions |
| ghidra | ok | 15.94 |  |
| transformations | ok | 2.24 |  |
| vm_analysis | ok | 0.04 |  |
| constraints | ok |  |  |
| symbolic_analysis | ok |  |  |
| resource_extraction | ok | 0.02 |  |
| flag_detection | ok | 0.01 |  |

**Backend comparison / disagreements:**

- function count: capstone=133 ghidra=184 (common 133)
- 51 functions found only by Ghidra (unreached by direct calls - indirect calls, tail calls or jump tables): 0x140001000, 0x140001010, 0x140001420, 0x140001470, 0x140001480, 0x140001560, 0x1400015b0, 0x140001660
- top functions - ghidra: mark_section_writable(16), _FindPESectionByName(10), main(8), __report_error(8), __mingw_invalidParameterHandler(0) | capstone: sub_14000d020(24.6), sub_140002c50(22.2), sub_14000f3c0(21.2), sub_140009980(20.2), sub_140008b60(19.1)
- function count: capstone=133 r2=167 common=133
- main() found only by r2 at 0x140001490

## 11. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e11_pe.exe
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e11_pe.exe
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e11_pe.exe
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e11_pe.exe
r2 -2 -q -e log.level=0 -c 'e scr.color=0; e bin.relocs.apply=true; aaa; ij; aflj; izj; iij; iEj; iSj' /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e11_pe.exe
/usr/share/ghidra/support/analyzeHeadless /tmp/revtk_ghidra_rkdlx547 revtk -import /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e11_pe.exe -overwrite -scriptPath /home/gautam/THM/AI/rev-toolkit/ghidra_scripts -postScript ExportAnalysis.java /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e11_pe/ghidra 25 0x14000d020,0x140002c50,0x14000f3c0,0x140009980,0x140008b60,0x140001490,0x140001870,0x14000ffc0,0x1400086a0,0x1400074b0,0x140001650,0x140001db0,0x140002120,0x14000bb00,0x140006960 30 -deleteProject -analysisTimeoutPerFile 119 -max-cpu 4
```

## 12. Manual next steps

1. Edit constraints/z3_template.py (or spec_template.yaml) with the equations from the decompiled check, then run it. The tool will not invent equations it did not see.
2. Read sub_14000d020 @ 0x14000d020 (score 24.6: 7 byte-vs-constant compares (char-by-char check); 6 xor operations; bit shifts/rotations). Ghidra: press G, enter 0x14000d020. r2: `s 0x14000d020; pdf`.
3. Read sub_140002c50 @ 0x140002c50 (score 22.2: 10 byte-vs-constant compares (char-by-char check); 3 xor operations; bit shifts/rotations). Ghidra: press G, enter 0x140002c50. r2: `s 0x140002c50; pdf`.
4. Read sub_14000f3c0 @ 0x14000f3c0 (score 21.2: 5 byte-vs-constant compares (char-by-char check); 2 xor operations; bit shifts/rotations). Ghidra: press G, enter 0x14000f3c0. r2: `s 0x14000f3c0; pdf`.
5. Arithmetic-heavy check detected: transcribe equations into constraints/z3_template.py and solve.
6. [anti-debugging] Locate the check (xref to ptrace/IsDebuggerPresent) and note what it changes – some challenges alter the KEY when a debugger is detected
7. [anti-debugging] Study statically, or in the sandbox patch the conditional jump on a COPY
8. [vm-interpreter] Identify the VM state: instruction pointer, registers/stack array, bytecode pointer
9. [vm-interpreter] Map each case/handler to semantics; fill practice_solvers/isa_template_*.yaml
10. [char-by-char] Read the compare chain; map each buffer index to the immediate compared
11. [char-by-char] Undo any per-byte transform applied between the load and the compare
12. [vm-interpreter] Find fetch-decode-execute loop; map opcodes to handlers
13. [vm-interpreter] Write a disassembler (ISA YAML), then emulate or translate to Z3
14. [password-compare] Find callers of the compare function (imports.csv / cross_references.json)
15. [password-compare] Determine what the second argument is built from (constant, decoded buffer, computed)
16. [ascii-arithmetic] Recover the constant; apply the inverse (sub for add)
17. [modular-arithmetic] For c*k mod m == v, multiply by the modular inverse of k
18. [control-flow-flattening] Identify the state variable and dispatcher; trace state transitions; or treat as black box
19. [linear-equations] Transcribe each equation from the decompiled check (keep integer widths)
20. [linear-equations] Solve with Z3 (constraints/z3_template.py) or Gaussian elimination
21. [anti-debugging] Locate the check; note if it alters keys instead of exiting; patch a copy or analyse statically

## 13. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
