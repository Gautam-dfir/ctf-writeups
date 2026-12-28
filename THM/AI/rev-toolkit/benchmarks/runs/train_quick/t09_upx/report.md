# Reverse engineering report: `t09_upx`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | ELF 64-bit LSB executable, x86-64, version 1 (GNU/Linux), statically linked, no section header |
| Format | elf |
| Size | 364872 |
| SHA-256 | 68430340687ec810757860f49dee50d6851e9a88568028bd3648c78a2105548e |
| MD5 | fb0b491ab369d781d5c47602ab59e92c |
| Architecture | x86_64 64-bit little |
| Entry point | 0x51abd8 |
| main() | - |
| Language/compiler | c |
| Stripped | True |
| Static | True |
| Entropy | 7.9161 |
| Suspected category | encoding |
| Analysis time | 4.32 s (quick mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| medium | unverified | `flag{p4ck3d_w1th_upx}` | unpacked:t09_upx.unpacked:referenced@0x495030 | transformation search | 0x95030 / 0x495030 | xor 0x42 |
| low | unverified | `lactf{ `{y/zhhf"fdve/pl}` | unpacked:t09_upx.unpacked:referenced@0x49a97a | transformation search | 0x9a97a / 0x49a97a | repeating xor key=0f000d1a09 (b'\x0f\x00\r\x1a\t') derived from known prefix b'lactf{' |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Single-byte / repeating-key XOR | encoding | 4.0 | low | signal transform_xor=True |
| Packed binary | advanced | 4.0 | high | signal upx=True |
| Anti-debugging indicators | advanced | 3.0 | medium | hypothesis anti-debugging |
| Stripped binary | advanced | 1.0 | low | stripped=True |
| Statically linked binary | advanced | 1.0 | low | static=True |

## 4. Important functions


## 5. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x7b3 | 0x4007b3 | LOAD0 | `A{AwP` | - |
| 0x95b | 0x40095b | LOAD0 | `?{?j` | - |
| 0x9e4 | 0x4009e4 | LOAD0 | `P.#{]m` | - |
| 0x13c7 | 0x4cb3c7 | LOAD1 | `{2x+` | - |
| 0x1962 | 0x4cb962 | LOAD1 | `={S7` | - |
| 0x1e65 | 0x4cbe65 | LOAD1 | `'K{v` | - |
| 0x245f | 0x4cc45f | LOAD1 | `{LËL` | - |
| 0x2cb4 | 0x4cccb4 | LOAD1 | `{[~L` | - |
| 0x2dfc | 0x4ccdfc | LOAD1 | `UU^{JM6` | - |
| 0x328c | 0x4cd28c | LOAD1 | `{-D;>Qf` | - |
| 0x362b | 0x4cd62b | LOAD1 | `>ǋT{;` | - |
| 0x3ba6 | 0x4cdba6 | LOAD1 | `pP%T{` | - |
| 0x55a9 | 0x4cf5a9 | LOAD1 | `{mއC` | - |
| 0x56fb | 0x4cf6fb | LOAD1 | `8\٬R{` | - |
| 0x6f7c | 0x4d0f7c | LOAD1 | `S{u>F` | - |
| 0x7079 | 0x4d1079 | LOAD1 | `L+{8` | - |
| 0x763a | 0x4d163a | LOAD1 | `{@[[` | - |
| 0x7b4c | 0x4d1b4c | LOAD1 | `:T{uoswPP` | - |
| 0x7f40 | 0x4d1f40 | LOAD1 | `{D&k` | - |
| 0x8945 | 0x4d2945 | LOAD1 | `"~{a` | - |
| 0x8a87 | 0x4d2a87 | LOAD1 | `{([ ` | - |
| 0x8ef5 | 0x4d2ef5 | LOAD1 | `6{8-H` | - |
| 0x967a | 0x4d367a | LOAD1 | `2GM~h}}{5` | - |
| 0x9b03 | 0x4d3b03 | LOAD1 | `us6{CF` | - |
| 0xa0a2 | 0x4d40a2 | LOAD1 | `/pH'PL{H` | - |
| 0xa23d | 0x4d423d | LOAD1 | `S{S/V` | - |
| 0xa338 | 0x4d4338 | LOAD1 | `{dcD` | - |
| 0xa7fb | 0x4d47fb | LOAD1 | `н{2H` | - |
| 0xa957 | 0x4d4957 | LOAD1 | `f_{P` | - |
| 0xa957 | 0x4d4957 | LOAD1 | `f_{Pʮs` | - |
| 0xa96c | 0x4d496c | LOAD1 | `Ci~{` | - |
| 0xcbd8 | 0x4d6bd8 | LOAD1 | `]{2i ` | - |
| 0xced5 | 0x4d6ed5 | LOAD1 | `nb/{` | - |
| 0xdbdb | 0x4d7bdb | LOAD1 | `6'{s` | - |
| 0xe53c | 0x4d853c | LOAD1 | `K{Ѽ0` | - |
| 0xf40c | 0x4d940c | LOAD1 | `2{1TE` | - |
| 0xfbf4 | 0x4d9bf4 | LOAD1 | `5J_)6HRHb{` | - |
| 0xfcb3 | 0x4d9cb3 | LOAD1 | `f'p{` | - |
| 0xfea2 | 0x4d9ea2 | LOAD1 | `@2{-r` | - |
| 0x103a7 | 0x4da3a7 | LOAD1 | `I{?!` | - |

## 6. Binary structure & protections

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

- high-entropy section LOAD0 (7.611)
- high-entropy section LOAD1 (7.918)
- section header table missing/stripped

| Section | VA | Offset | Size | Perm | Entropy |
|---|---|---|---|---|---|
| LOAD0 | 0x400000 | 0x0 | 4096 | RW- | 7.611 |
| LOAD1 | 0x4ca000 | 0x0 | 333539 | R-X | 7.918 |

## 7. Hypotheses

- **anti-debugging** (medium): [unpacked] Anti-debugging / anti-analysis indicators present
  - evidence: rdtsc timing instruction
  - evidence: .init_array has 2 constructors
- **vm-interpreter** (medium): [unpacked] Custom virtual machine / bytecode interpreter suspected
  - evidence: printf_positional: dispatch on mem with 5 opcode values, 1 jump table(s), 165 loop(s)
  - evidence: execute_stack_op: dispatch on dl with 12 opcode values, 4 jump table(s), 93 loop(s)
  - evidence: sysconf: dispatch on ebx with 13 opcode values, 3 jump table(s), 54 loop(s)
  - evidence: handle_amd: dispatch on esi with 6 opcode values, 3 jump table(s), 25 loop(s)
  - evidence: round_and_return: dispatch on rbx with 0 opcode values, 0 jump table(s), 15 loop(s)
- **char-by-char** (high): [unpacked] Character-by-character validation
  - evidence: signal char_checks=True
  - evidence: signal many_printable_cmps=True
- **xor-single** (high): [unpacked] Single-byte / repeating-key XOR
  - evidence: signal transform_xor=True
  - evidence: signal xor_loop=True
- **vm-interpreter** (medium): [unpacked] Custom VM / bytecode interpreter
  - evidence: signal vm_dispatch=True
  - evidence: hypothesis vm-interpreter
- **array-compare** (medium): [unpacked] Encoded array comparison
  - evidence: signal int_array=True
  - evidence: signal has_byte_blobs=True
  - evidence: signal xor_loop=True
- **stack-strings** (low): [unpacked] Stack-constructed strings
  - evidence: signal stack_strings=True
- **control-flow-flattening** (low): [unpacked] Control-flow flattening / OLLVM
  - evidence: signal cff_suspected=True
- **anti-debugging** (high): [unpacked] Anti-debugging indicators
  - evidence: hypothesis anti-debugging
  - evidence: signal rdtsc=True
- **static-linked** (low): [unpacked] Statically linked binary
  - evidence: static=True
- **xor-single** (low): Single-byte / repeating-key XOR
  - evidence: signal transform_xor=True
- **packed** (high): Packed binary
  - evidence: signal upx=True
- **anti-debugging** (medium): Anti-debugging indicators
  - evidence: hypothesis anti-debugging
- **stripped** (low): Stripped binary
  - evidence: stripped=True
- **static-linked** (low): Statically linked binary
  - evidence: static=True

## 8. Investigation methodology (decision log)

**1. activate elf_analysis** _(module elf_analysis, outcome: pending)_
- Discovered: ELF header (\x7fELF)
- Why it matters: ELF structure gives architecture, linking, symbols, imports and protections
- Evidence: ELF 64-bit LSB executable, x86-64, version 1 (GNU/Linux), statically linked, no section header
- Expected: sections, imports (PLT map), protections, compiler & language indicators
- If it fails: use readelf -a / LIEF manually if pyelftools cannot parse a malformed header

**2. upx -d on a working copy (repair tampered magic if needed), then analyse the result** _(module packing_detection, outcome: success)_
- Discovered: UPX signatures: [{'signature': 'UPX!', 'offset': 236}, {'signature': '$Info: This file is packed with the UPX', 'offset': 331095}]
- Why it matters: The real code is compressed; static analysis of the stub is useless
- Evidence: {'signature': 'UPX!', 'offset': 236}; {'signature': '$Info: This file is packed with the UPX', 'offset': 331095}
- Expected: an unpacked executable that is analysed recursively
- If it fails: dynamic unpacking: break at OEP in the sandbox and dump memory

## 9. Module status

| Module | State | Time (s) | Note |
|---|---|---|---|
| identification | ok | 0.02 |  |
| elf_analysis | ok | 0.09 |  |
| packing_detection | ok |  |  |
| upx_unpack | ok | 0.01 |  |
| strings | ok | 0.04 |  |
| decode_strings | ok |  |  |
| flag_detection | ok |  |  |

## 10. Child investigations

- `/home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t09_upx/work/t09_upx.unpacked` (unpacked, elf): category basic, flags ['flag{p4ck3d_w1th_upx}', 'lactf{ `{y/zhhf"fdve/pl}'], top [('main', '0x4017e5', 29.5), ('_dl_map_object_from_fd.constprop.0', '0x4758e0', 9.68), ('printf_positional', '0x404fa0', 8.12)] → [report](/home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t09_upx/children/t09_upx.unpacked/report.md)

## 11. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t09_upx
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t09_upx
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t09_upx
checksec --output=json --file=/home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t09_upx
upx -d -o /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t09_upx/work/t09_upx.unpacked /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t09_upx/work/t09_upx.upx_copy
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t09_upx
```

## 12. Manual next steps

1. [t09_upx.unpacked] Edit constraints/z3_template.py (or spec_template.yaml) with the equations from the decompiled check, then run it. The tool will not invent equations it did not see.
2. [t09_upx.unpacked] Symbolic execution looks appropriate: review and run /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t09_upx/children/t09_upx.unpacked/practice_solvers/angr_solve.py (or re-run with --symbolic).
3. [t09_upx.unpacked] Read main @ 0x4017e5 (score 29.5: references success message; references flag-like string; checks length (strlen)). Ghidra: press G, enter 0x4017e5. r2: `s 0x4017e5; pdf`.
4. [t09_upx.unpacked] Read _dl_map_object_from_fd.constprop.0 @ 0x4758e0 (score 9.68: references failure message; calls compare function(s): strcmp; checks length (strlen)). Ghidra: press G, enter 0x4758e0. r2: `s 0x4758e0; pdf`.
5. [t09_upx.unpacked] Read printf_positional @ 0x404fa0 (score 8.12: references failure message; checks length (strlen); 4 byte-vs-constant compares (char-by-char check)). Ghidra: press G, enter 0x404fa0. r2: `s 0x404fa0; pdf`.
6. [t09_upx.unpacked] Ghidra results unavailable – open the binary in the Ghidra GUI or run with --deep.
7. [t09_upx.unpacked] [anti-debugging] Locate the check (xref to ptrace/IsDebuggerPresent) and note what it changes – some challenges alter the KEY when a debugger is detected
8. [t09_upx.unpacked] [anti-debugging] Study statically, or in the sandbox patch the conditional jump on a COPY
9. [t09_upx.unpacked] [vm-interpreter] Identify the VM state: instruction pointer, registers/stack array, bytecode pointer
10. [t09_upx.unpacked] [vm-interpreter] Map each case/handler to semantics; fill practice_solvers/isa_template_*.yaml
11. [t09_upx.unpacked] [char-by-char] Read the compare chain; map each buffer index to the immediate compared
12. [t09_upx.unpacked] [char-by-char] Undo any per-byte transform applied between the load and the compare
13. [t09_upx.unpacked] [xor-single] Find the key (immediate in the loop, or derive from known prefix 'flag{' ^ ciphertext)
14. [t09_upx.unpacked] [xor-single] Check key length by looking for i % N in the loop
15. [t09_upx.unpacked] [vm-interpreter] Find fetch-decode-execute loop; map opcodes to handlers
16. [t09_upx.unpacked] [vm-interpreter] Write a disassembler (ISA YAML), then emulate or translate to Z3
17. [t09_upx.unpacked] [array-compare] Locate the expected array (data ref inside the compare loop)
18. [t09_upx.unpacked] [array-compare] Identify element width (byte / dword) and the per-element transform
19. [t09_upx.unpacked] [stack-strings] Concatenate mov-immediate writes in stack-offset order (little-endian immediates)
20. [t09_upx.unpacked] [control-flow-flattening] Identify the state variable and dispatcher; trace state transitions; or treat as black box
21. [t09_upx.unpacked] [anti-debugging] Locate the check; note if it alters keys instead of exiting; patch a copy or analyse statically
22. [t09_upx.unpacked] [static-linked] Identify libc functions by behaviour/signatures; ignore them, focus on main
23. Ghidra results unavailable – open the binary in the Ghidra GUI or run with --deep.
24. [anti-debugging] Locate the check (xref to ptrace/IsDebuggerPresent) and note what it changes – some challenges alter the KEY when a debugger is detected
25. [anti-debugging] Study statically, or in the sandbox patch the conditional jump on a COPY
26. [vm-interpreter] Identify the VM state: instruction pointer, registers/stack array, bytecode pointer
27. [vm-interpreter] Map each case/handler to semantics; fill practice_solvers/isa_template_*.yaml
28. [char-by-char] Read the compare chain; map each buffer index to the immediate compared
29. [char-by-char] Undo any per-byte transform applied between the load and the compare
30. [xor-single] Find the key (immediate in the loop, or derive from known prefix 'flag{' ^ ciphertext)
31. [xor-single] Check key length by looking for i % N in the loop
32. [vm-interpreter] Find fetch-decode-execute loop; map opcodes to handlers
33. [vm-interpreter] Write a disassembler (ISA YAML), then emulate or translate to Z3
34. [array-compare] Locate the expected array (data ref inside the compare loop)
35. [array-compare] Identify element width (byte / dword) and the per-element transform
36. [stack-strings] Concatenate mov-immediate writes in stack-offset order (little-endian immediates)
37. [control-flow-flattening] Identify the state variable and dispatcher; trace state transitions; or treat as black box
38. [anti-debugging] Locate the check; note if it alters keys instead of exiting; patch a copy or analyse statically
39. [static-linked] Identify libc functions by behaviour/signatures; ignore them, focus on main
40. [packed] Recognised packer -> unpack a copy; tampered UPX -> restore magic/section names
41. [packed] Unknown packer -> find OEP, dump memory in a VM/sandbox
42. [stripped] main = first argument of __libc_start_main (rdi on x86-64)
43. [stripped] Navigate from success string xrefs

## 13. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
