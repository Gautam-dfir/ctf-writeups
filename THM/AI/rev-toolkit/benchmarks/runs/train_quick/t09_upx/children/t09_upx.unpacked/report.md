# Reverse engineering report: `t09_upx.unpacked`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | ELF 64-bit LSB executable, x86-64, version 1 (GNU/Linux), statically linked, BuildID[sha1]=ffcf62a312f8a029de3a5377b50261b4dfd01d97, for GNU/Linux 3.2.0, not stripped |
| Format | elf |
| Size | 894832 |
| SHA-256 | 0f114a885d17fd692e2a51c2a950c91758a417cb6d3cb67c208ff29d9f32303e |
| MD5 | eda177ec059e2e61def1065db58f8e50 |
| Architecture | x86_64 64-bit little |
| Entry point | 0x4016c0 |
| main() | 0x4017e5 |
| Language/compiler | c / GCC: (Debian 15.3.0-2) 15.3.0 |
| Stripped | False |
| Static | True |
| Entropy | 6.1385 |
| Suspected category | basic |
| Analysis time | 4.24 s (quick mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| medium | unverified | `flag{p4ck3d_w1th_upx}` | referenced@0x495030 | transformation search | 0x95030 / 0x495030 | xor 0x42 |
| low | unverified | `lactf{ `{y/zhhf"fdve/pl}` | referenced@0x49a97a | transformation search | 0x9a97a / 0x49a97a | repeating xor key=0f000d1a09 (b'\x0f\x00\r\x1a\t') derived from known prefix b'lactf{' |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Character-by-character validation | basic | 6.0 | high | signal char_checks=True; signal many_printable_cmps=True |
| Single-byte / repeating-key XOR | encoding | 6.0 | high | signal transform_xor=True; signal xor_loop=True |
| Custom VM / bytecode interpreter | advanced | 5.0 | medium | signal vm_dispatch=True; hypothesis vm-interpreter |
| Encoded array comparison | basic | 4.0 | medium | signal int_array=True; signal has_byte_blobs=True; signal xor_loop=True |
| Stack-constructed strings | basic | 4.0 | low | signal stack_strings=True |
| Control-flow flattening / OLLVM | advanced | 4.0 | low | signal cff_suspected=True |
| Anti-debugging indicators | advanced | 4.0 | high | hypothesis anti-debugging; signal rdtsc=True |
| Statically linked binary | advanced | 1.0 | low | static=True |

## 4. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `main` | 0x4017e5 | 29.5 | references success message; references flag-like string; checks length (strlen); 1 loop(s) |
| 2 | `_dl_map_object_from_fd.constprop.0` | 0x4758e0 | 9.68 | references failure message; calls compare function(s): strcmp; checks length (strlen); 2 byte-vs-constant compares (char-by-char check) |
| 3 | `printf_positional` | 0x404fa0 | 8.12 | references failure message; checks length (strlen); 4 byte-vs-constant compares (char-by-char check); bit shifts/rotations |
| 4 | `malloc` | 0x41dec0 | 7.9 | 6 xor operations; bit shifts/rotations; 8 loop(s) |
| 5 | `____strtof_l_internal` | 0x444ce0 | 7.83 | checks length (strlen); 12 byte-vs-constant compares (char-by-char check); 8 xor operations; bit shifts/rotations |
| 6 | `____strtof128_l_internal` | 0x44cb30 | 7.83 | checks length (strlen); 12 byte-vs-constant compares (char-by-char check); 8 xor operations; bit shifts/rotations |
| 7 | `_dl_debug_vdprintf` | 0x47a270 | 7.72 | references failure message; 8 byte-vs-constant compares (char-by-char check); bit shifts/rotations; 39 loop(s) |
| 8 | `____strtod_l_internal` | 0x441f80 | 7.67 | checks length (strlen); 12 byte-vs-constant compares (char-by-char check); 7 xor operations; bit shifts/rotations |
| 9 | `____strtold_l_internal` | 0x4480f0 | 7.67 | checks length (strlen); 12 byte-vs-constant compares (char-by-char check); 7 xor operations; bit shifts/rotations |
| 10 | `__vfscanf_internal` | 0x409870 | 7.55 | checks length (strlen); 25 byte-vs-constant compares (char-by-char check); 2 xor operations; bit shifts/rotations |
| 11 | `__printf_buffer` | 0x407010 | 7.47 | checks length (strlen); 23 byte-vs-constant compares (char-by-char check); bit shifts/rotations; 199 loop(s) |
| 12 | `_nl_load_domain` | 0x43c8a0 | 7.4 | checks length (strlen); 27 byte-vs-constant compares (char-by-char check); bit shifts/rotations; 185 loop(s) |
| 13 | `_dl_exception_create_format` | 0x472960 | 7.38 | references failure message; checks length (strlen); 4 byte-vs-constant compares (char-by-char check); 16 loop(s) |
| 14 | `_nl_find_locale` | 0x47e880 | 7.25 | calls compare function(s): strcmp; checks length (strlen); 11 byte-vs-constant compares (char-by-char check); 55 loop(s) |
| 15 | `_IO_new_file_fopen` | 0x414680 | 7.05 | calls compare function(s): strstr; 2 byte-vs-constant compares (char-by-char check); bit shifts/rotations; 26 loop(s) |

## 5. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x1366f | 0x41366f | .text | `{(H9` | - |
| 0x310b2 | 0x4310b2 | .text | `=y{	` | - |
| 0x310ca | 0x4310ca | .text | `=a{	` | - |
| 0x310dd | 0x4310dd | .text | `=N{	` | - |
| 0x524f2 | 0x4524f2 | .text | `.t{H` | - |
| 0x56889 | 0x456889 | .text | `{8H)` | - |
| 0x7a411 | 0x47a411 | .text | `<lt{<ztw<s` | - |
| 0x907c8 | 0x4907c8 | .text | `{	zt` | - |
| 0x95041 | 0x495041 | .rodata | `72:?flag> ` | main |
| 0x95051 | 0x495051 | .rodata | `Nope` | main |
| 0x95056 | 0x495056 | .rodata | `Correct!` | main |
| 0x95560 | 0x495560 | .rodata | `Fatal glibc error: %s:%s (%s): assertion failed: %s` | __libc_assert_fail |
| 0x955a8 | 0x4955a8 | .rodata | `(mode_flags & PRINTF_FORTIFY) != 0` | printf_positional |
| 0x955d0 | 0x4955d0 | .rodata | `*** invalid %N$ use detected ***` | printf_positional |
| 0x95690 | 0x495690 | .rodata | `Fatal error: glibc detected an invalid stdio handle` | _IO_vtable_check |
| 0x956c8 | 0x4956c8 | .rodata | `munmap_chunk(): invalid pointer` | munmap_chunk |
| 0x95bc0 | 0x495bc0 | .rodata | `free(): invalid next size (normal)` | _int_free_merge_chunk |
| 0x95da0 | 0x495da0 | .rodata | `malloc(): invalid size (unsorted)` | _int_malloc |
| 0x95dc8 | 0x495dc8 | .rodata | `malloc(): invalid next size (unsorted)` | _int_malloc |
| 0x95e58 | 0x495e58 | .rodata | `malloc(): invalid next->prev_inuse (unsorted)` | _int_malloc |
| 0x96298 | 0x496298 | .rodata | `mremap_chunk(): invalid pointer` | __libc_realloc |
| 0x96430 | 0x496430 | .rodata | `status == __GCONV_OK // status == __GCONV_EMPTY_INPUT // status == __GCONV_ILLEG` | __wcrtomb_internal, mbrtowc, wcsrtombs |
| 0x96788 | 0x496788 | .rodata | `Failed loading %lu audit modules, %lu are supported.` | _dl_tls_static_surplus_init |
| 0x969f9 | 0x4969f9 | .rodata | `WARNING: Unsupported flag value(s) of 0x%x in DT_FLAGS_1.` | - |
| 0x96b98 | 0x496b98 | .rodata | `inend != &bytebuf[MAX_NEEDED_INPUT]` | __gconv_transform_internal_ascii, __gconv_transform_internal_ucs2, __gconv_trans |
| 0x97260 | 0x497260 | .rodata | `Can not access a needed shared library` | - |
| 0x97288 | 0x497288 | .rodata | `Accessing a corrupted shared library` | - |
| 0x97328 | 0x497328 | .rodata | `Invalid or incomplete multibyte or wide character` | - |
| 0x973b0 | 0x4973b0 | .rodata | `Protocol wrong type for socket` | - |
| 0x97598 | 0x497598 | .rodata | `e != EDEADLK // (kind != PTHREAD_MUTEX_ERRORCHECK_NP && kind != PTHREAD_MUTEX_RE` | __pthread_mutex_cond_lock_full, __pthread_mutex_lock_full |
| 0x97628 | 0x497628 | .rodata | `type == PTHREAD_MUTEX_ERRORCHECK_NP` | __pthread_mutex_cond_lock, __pthread_mutex_lock, __pthread_mutex_unlock_usercnt |
| 0x97888 | 0x497888 | .rodata | `Fatal error: invalid format in exception string` | _dl_exception_create_format |
| 0x97d00 | 0x497d00 | .rodata | `failed to map segment from shared object` | _dl_map_object_from_fd.constprop.0 |
| 0x98040 | 0x498040 | .rodata | `error due to GNU_PROPERTY_1_NEEDED_INDIRECT_EXTERN_ACCESS` | do_lookup_x |
| 0x980b8 | 0x4980b8 | .rodata | `version == NULL // !(flags & DL_LOOKUP_RETURN_NEWEST)` | _dl_lookup_symbol_x |
| 0x98178 | 0x498178 | .rodata | `marking %s [%lu] as NODELETE due to memory allocation failure` | _dl_lookup_symbol_x |
| 0x98a50 | 0x498a50 | .rodata | `invalid target namespace in dlmopen()` | _dl_open |
| 0x98b78 | 0x498b78 | .rodata | `checking for version '%s' in file %s [%lu] required by file %s [%lu]` | _dl_check_map_versions |
| 0x99171 | 0x499171 | .rodata | `correction >= 0` | sysmalloc |
| 0x991d9 | 0x4991d9 | .rodata | `realloc(): invalid old size` | _int_realloc |

**Stack strings (rebuilt from mov-immediate sequences):**

- 0x42fd67: `Slow_BSF`

## 6. Relevant constants (with origin)

- `.rodata+0xa` (bytes, 34 bytes, VA 0x49500a): `808000008000ffff7fffffff7f7f0000803f0000c07f0000807f000080ff0000…`
- `.rodata+0x30` (bytes, 372 bytes, VA 0x495030): `242e2325393276212971261d3573362a1d37323a3f666c61673e200025363373…`
- `.rodata+0x1c0` (bytes, 207 bytes, VA 0x4951c0): `09292929292929090a29290c29000b0c0c29292929290d000029290e290d0e0c…`
- `.rodata+0x2a0` (bytes, 598 bytes, VA 0x4952a0): `0604200000200000080420000040000009042000008000000a02200300200000…`
- `.rodata+0x530` (bytes, 100 bytes, VA 0x495530): `466174616c20676c696263206572726f723a2043616e6e6f7420616c6c6f6361…`
- `.rodata+0x628` (bytes, 156 bytes, VA 0x495628): `2a2a2a2070726f63667320636f756c64206e6f74206f70656e202a2a2a0a0000…`
- `.rodata+0x6c8` (bytes, 68 bytes, VA 0x4956c8): `6d756e6d61705f6368756e6b28293a20696e76616c696420706f696e74657200…`
- `.rodata+0x710` (bytes, 114 bytes, VA 0x495710): `20203c73697a652066726f6d3d22257a752220746f3d22257a752220746f7461…`
- `.rodata+0x788` (bytes, 121 bytes, VA 0x495788): `3c2f73697a65733e0a3c746f74616c20747970653d22726573742220636f756e…`
- `.rodata+0x808` (bytes, 108 bytes, VA 0x495808): `3c61737061636520747970653d22746f74616c222073697a653d22257a75222f…`
- `.rodata+0x878` (bytes, 308 bytes, VA 0x495878): `3c61737061636520747970653d22746f74616c222073697a653d22257a75222f…`
- `.rodata+0xa60` (bytes, 83 bytes, VA 0x495a60): `6e65775f73697a65203e2030202626206e65775f73697a65203c20286c6f6e67…`
- `.rodata+0xab8` (bytes, 257 bytes, VA 0x495ab8): `2828756e7369676e6564206c6f6e672920282863686172202a292070202b206e…`
- `.rodata+0xc20` (bytes, 164 bytes, VA 0x495c20): `286f6c645f746f70203d3d20696e697469616c5f746f70202861762920262620…`
- `.rodata+0xd70` (bytes, 81 bytes, VA 0x495d70): `6d616c6c6f6328293a20736d616c6c62696e20646f75626c65206c696e6b6564…`
- Magic constants in code: djb2 hash seed 5381

## 7. Binary structure & protections

| Protection | Value |
|---|---|
| PIE | False |
| NX | True |
| Canary | True |
| RELRO | partial |
| FORTIFY | True |
| Stripped | False |
| Static | True |
| Debug info | False |
| RWX segments | [] |

_For reversing, Stripped/Static/Debug-info/TLS-callbacks matter; NX, canary, RELRO, CFG are exploitation mitigations and can be ignored when reconstructing validation logic._

**Anomalies:**

- non-standard section rodata.cst32 (R--, entropy 1.585)
- .init_array has 2 entries - code may run before main (anti-debug/decryption constructors)

| Section | VA | Offset | Size | Perm | Entropy |
|---|---|---|---|---|---|
| .note.gnu.build-id | 0x4002a8 | 0x2a8 | 36 | R-- | 4.247 |
| .rela.plt | 0x4002d0 | 0x2d0 | 552 | R-- | 2.142 |
| .init | 0x401000 | 0x1000 | 23 | R-X | 3.567 |
| .plt | 0x401018 | 0x1018 | 184 | R-X | 3.0 |
| .text | 0x401100 | 0x1100 | 604285 | R-X | 6.426 |
| .fini | 0x494980 | 0x94980 | 9 | R-X | 2.503 |
| .rodata | 0x495000 | 0x95000 | 117292 | R-- | 4.772 |
| .stapsdt.base | 0x4b1a2c | 0xb1a2c | 1 | R-- | -0.0 |
| rodata.cst32 | 0x4b1a40 | 0xb1a40 | 96 | R-- | 1.585 |
| .eh_frame | 0x4b1aa0 | 0xb1aa0 | 47196 | R-- | 5.132 |
| .gcc_except_table | 0x4bd2fc | 0xbd2fc | 270 | R-- | 4.559 |
| .note.gnu.property | 0x4bd410 | 0xbd410 | 32 | R-- | 2.055 |
| .note.ABI-tag | 0x4bd430 | 0xbd430 | 32 | R-- | 1.561 |
| .tdata | 0x4be128 | 0xbe128 | 56 | RW- | 2.168 |
| .tbss | 0x4be160 | 0xbe160 | 24 | RW- | 0.0 |
| .init_array | 0x4be160 | 0xbe160 | 16 | RW- | 1.799 |
| .fini_array | 0x4be170 | 0xbe170 | 16 | RW- | 1.799 |
| .data.rel.ro | 0x4be180 | 0xbe180 | 15816 | RW- | 2.599 |
| .got | 0x4c1f48 | 0xc1f48 | 152 | RW- | 0.923 |
| .got.plt | 0x4c1fe8 | 0xc1fe8 | 208 | RW- | 1.943 |
| .data | 0x4c20c0 | 0xc20c0 | 6528 | RW- | 0.73 |
| .bss | 0x4c3a40 | 0xc3a40 | 22568 | RW- | 0.0 |
| .comment | 0x0 | 0xc3a40 | 30 | --- | 4.148 |
| .note.stapsdt | 0x0 | 0xc3a60 | 5752 | --- | 4.283 |
| .symtab | 0x0 | 0xc50d8 | 52776 | --- | 3.269 |
| .strtab | 0x0 | 0xd1f00 | 32864 | --- | 4.599 |
| .shstrtab | 0x0 | 0xd9f60 | 268 | --- | 4.198 |

## 8. Hypotheses

- **anti-debugging** (medium): Anti-debugging / anti-analysis indicators present
  - evidence: rdtsc timing instruction
  - evidence: .init_array has 2 constructors
- **vm-interpreter** (medium): Custom virtual machine / bytecode interpreter suspected
  - evidence: printf_positional: dispatch on mem with 5 opcode values, 1 jump table(s), 165 loop(s)
  - evidence: execute_stack_op: dispatch on dl with 12 opcode values, 4 jump table(s), 93 loop(s)
  - evidence: sysconf: dispatch on ebx with 13 opcode values, 3 jump table(s), 54 loop(s)
  - evidence: handle_amd: dispatch on esi with 6 opcode values, 3 jump table(s), 25 loop(s)
  - evidence: round_and_return: dispatch on rbx with 0 opcode values, 0 jump table(s), 15 loop(s)
- **char-by-char** (high): Character-by-character validation
  - evidence: signal char_checks=True
  - evidence: signal many_printable_cmps=True
- **xor-single** (high): Single-byte / repeating-key XOR
  - evidence: signal transform_xor=True
  - evidence: signal xor_loop=True
- **vm-interpreter** (medium): Custom VM / bytecode interpreter
  - evidence: signal vm_dispatch=True
  - evidence: hypothesis vm-interpreter
- **array-compare** (medium): Encoded array comparison
  - evidence: signal int_array=True
  - evidence: signal has_byte_blobs=True
  - evidence: signal xor_loop=True
- **stack-strings** (low): Stack-constructed strings
  - evidence: signal stack_strings=True
- **control-flow-flattening** (low): Control-flow flattening / OLLVM
  - evidence: signal cff_suspected=True
- **anti-debugging** (high): Anti-debugging indicators
  - evidence: hypothesis anti-debugging
  - evidence: signal rdtsc=True
- **static-linked** (low): Statically linked binary
  - evidence: static=True

## 9. Investigation methodology (decision log)

**1. activate elf_analysis** _(module elf_analysis, outcome: pending)_
- Discovered: ELF header (\x7fELF)
- Why it matters: ELF structure gives architecture, linking, symbols, imports and protections
- Evidence: ELF 64-bit LSB executable, x86-64, version 1 (GNU/Linux), statically linked, BuildID[sha1]=ffcf62a312f8a029de3a5377b5026
- Expected: sections, imports (PLT map), protections, compiler & language indicators
- If it fails: use readelf -a / LIEF manually if pyelftools cannot parse a malformed header

**2. brute-force single-parameter transforms + repeating-xor key derived from known flag prefix + custom base64 alphabets** _(module transformations, outcome: pending)_
- Discovered: 774 candidate byte arrays/constants in data sections
- Why it matters: encoded flags are usually stored as a byte array that the check transforms (xor/add/rol/base64) before comparing
- Evidence: .rodata+0xa len=34 H=2.36; .rodata+0x30 len=372 H=4.3; .rodata+0x1c0 len=207 H=2.95; .rodata+0x2a0 len=598 H=4.17; .rodata+0x530 len=100 H=4.34
- Expected: decoded flag candidates with exact transform chain
- If it fails: reconstruct the transform from decompiled code and use the Pipeline API / Z3

**3. Z3 bit-vector model (template generated for review)** _(module constraints, outcome: pending)_
- Discovered: arithmetic/bitwise-heavy validation (xor_loop, shift_rot)
- Why it matters: when each input byte is mixed with others, a constraint solver recovers the input faster than manual inversion
- Evidence: main: mul/div=0 xor=1 cmp=3; _dl_map_object_from_fd.constprop.0: mul/div=14 xor=2 cmp=171; printf_positional: mul/div=2 xor=1 cmp=199
- Expected: a model that satisfies all transcribed constraints
- If it fails: check sign/overflow semantics (use wider bit-vectors), split constraints, or use angr

**4. angr explore(find=success, avoid=failure) with symbolic argv[1]** _(module symbolic_analysis, outcome: skipped)_
- Discovered: success branch refs ['0x401898', '0x41c210'], failure refs ['0x40182e', '0x401876', '0x40431d']
- Why it matters: a single success path guarded by input-dependent branches is the textbook angr case
- Evidence: 1158 functions; input via argv; length from strlen compare: 21
- Expected: concrete input that reaches the success message
- If it fails: path explosion/unsupported calls -> hook functions, constrain length/charset, or use Z3 on the transcribed check

## 10. Module status

| Module | State | Time (s) | Note |
|---|---|---|---|
| identification | ok | 0.02 |  |
| elf_analysis | ok | 0.12 |  |
| packing_detection | ok | 0.01 |  |
| strings | ok | 0.09 |  |
| decode_strings | ok | 0.01 |  |
| data_blobs | ok | 0.01 |  |
| stack_strings | ok | 0.65 |  |
| static_capstone | ok | 1.29 |  |
| ghidra | skipped |  | quick mode |
| radare2 | skipped |  | quick mode |
| transformations | ok | 1.81 |  |
| vm_analysis | ok | 0.02 |  |
| constraints | ok |  |  |
| symbolic_analysis | ok |  |  |
| resource_extraction | ok | 0.03 |  |
| flag_detection | ok | 0.01 |  |

## 11. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t09_upx/work/t09_upx.unpacked
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t09_upx/work/t09_upx.unpacked
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t09_upx/work/t09_upx.unpacked
checksec --output=json --file=/home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t09_upx/work/t09_upx.unpacked
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t09_upx/work/t09_upx.unpacked
```

## 12. Manual next steps

1. Edit constraints/z3_template.py (or spec_template.yaml) with the equations from the decompiled check, then run it. The tool will not invent equations it did not see.
2. Symbolic execution looks appropriate: review and run /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t09_upx/children/t09_upx.unpacked/practice_solvers/angr_solve.py (or re-run with --symbolic).
3. Read main @ 0x4017e5 (score 29.5: references success message; references flag-like string; checks length (strlen)). Ghidra: press G, enter 0x4017e5. r2: `s 0x4017e5; pdf`.
4. Read _dl_map_object_from_fd.constprop.0 @ 0x4758e0 (score 9.68: references failure message; calls compare function(s): strcmp; checks length (strlen)). Ghidra: press G, enter 0x4758e0. r2: `s 0x4758e0; pdf`.
5. Read printf_positional @ 0x404fa0 (score 8.12: references failure message; checks length (strlen); 4 byte-vs-constant compares (char-by-char check)). Ghidra: press G, enter 0x404fa0. r2: `s 0x404fa0; pdf`.
6. Ghidra results unavailable – open the binary in the Ghidra GUI or run with --deep.
7. [anti-debugging] Locate the check (xref to ptrace/IsDebuggerPresent) and note what it changes – some challenges alter the KEY when a debugger is detected
8. [anti-debugging] Study statically, or in the sandbox patch the conditional jump on a COPY
9. [vm-interpreter] Identify the VM state: instruction pointer, registers/stack array, bytecode pointer
10. [vm-interpreter] Map each case/handler to semantics; fill practice_solvers/isa_template_*.yaml
11. [char-by-char] Read the compare chain; map each buffer index to the immediate compared
12. [char-by-char] Undo any per-byte transform applied between the load and the compare
13. [xor-single] Find the key (immediate in the loop, or derive from known prefix 'flag{' ^ ciphertext)
14. [xor-single] Check key length by looking for i % N in the loop
15. [vm-interpreter] Find fetch-decode-execute loop; map opcodes to handlers
16. [vm-interpreter] Write a disassembler (ISA YAML), then emulate or translate to Z3
17. [array-compare] Locate the expected array (data ref inside the compare loop)
18. [array-compare] Identify element width (byte / dword) and the per-element transform
19. [stack-strings] Concatenate mov-immediate writes in stack-offset order (little-endian immediates)
20. [control-flow-flattening] Identify the state variable and dispatcher; trace state transitions; or treat as black box
21. [anti-debugging] Locate the check; note if it alters keys instead of exiting; patch a copy or analyse statically
22. [static-linked] Identify libc functions by behaviour/signatures; ignore them, focus on main

## 13. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
