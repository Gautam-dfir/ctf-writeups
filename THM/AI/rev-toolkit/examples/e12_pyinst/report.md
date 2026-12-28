# Reverse engineering report: `e12_pyinst`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=fcaa27fcfd2016454056528c3d85edfedb0fd5b5, for GNU/Linux 3.2.0, stripped |
| Format | elf |
| Size | 9313040 |
| SHA-256 | 9e73c5626a9391054d93fd05015a620c517a2518c8c7279d2e98ad03957d9602 |
| MD5 | 6cfa70d5099e9a8e7b120ced0ebf19fb |
| Architecture | x86_64 64-bit little |
| Entry point | 0x2580 |
| main() | - |
| Language/compiler | python-pyinstaller |
| Stripped | True |
| Static | False |
| Entropy | 7.9943 |
| Suspected category | encoding |
| Analysis time | 2.77 s (standard mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| medium | unverified | `flag{py1nst4ll3r_k3y}` | pyinstaller-entry:e12_pyinst.pyc:pyc:<module>:str|base64 decode | transformation search | - / - | base64 decode → repeating xor key=6b3379 (b'k3y') derived from known prefix b'flag{' |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Single-byte / repeating-key XOR | encoding | 4.0 | low | signal transform_xor=True |
| Multiple encoding layers | encoding | 4.0 | low | signal multi_transform=True |
| Password comparison via libc compare | basic | 3.0 | low | imports ['memcmp', 'strcmp', 'strncmp'] |
| Base64 / Base32 / hex encoding | encoding | 3.0 | medium | signal base_decoded=True |
| Python bytecode / PyInstaller | platform | 3.0 | medium | language ['python-pyinstaller'] |
| Stripped binary | advanced | 1.0 | low | stripped=True |

## 4. Important functions


## 5. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x6dbd | 0x6dbd | .text | `[]A\A]A^A_À{` | - |
| 0x9024 | 0x9024 | .text | `{8Hǃ'P` | - |
| 0x90e5 | 0x90e5 | .text | `{([]A\A]A^` | - |
| 0xb034 | 0xb034 | .rodata | `Failed to read cookie!` | - |
| 0xb357 | 0xb357 | .rodata | `PyRun_SimpleStringFlags` | - |
| 0xb649 | 0xb649 | .rodata | `Tk_GetNumMainWindows` | - |
| 0xb6ba | 0xb6ba | .rodata | `Failed to extract entry: %s.` | - |
| 0xb786 | 0xb786 | .rodata | `pyi-python-flag` | - |
| 0xb815 | 0xb815 | .rodata | `Failed to open archive %s!` | - |
| 0xb8b5 | 0xb8b5 | .rodata | `Failed to set sys.argv: %s` | - |
| 0xb920 | 0xb920 | .rodata | `Failed to set 'verbose': %s` | - |
| 0xb954 | 0xb954 | .rodata | `Failed to set 'dev_mode': %s` | - |
| 0xb99f | 0xb99f | .rodata | `Failed to set 'xoptions': %s` | - |
| 0xb9bd | 0xb9bd | .rodata | `Failed to set program name!` | - |
| 0xb9da | 0xb9da | .rodata | `Failed to set sys.argv!` | - |
| 0xbb20 | 0xbb20 | .rodata | `Failed to extract %s: inflateInit() failed with return code %d!` | - |
| 0xbb68 | 0xbb68 | .rodata | `Failed to extract %s: failed to allocate temporary input buffer!` | - |
| 0xbbb0 | 0xbbb0 | .rodata | `Failed to extract %s: failed to allocate temporary output buffer!` | - |
| 0xbbf8 | 0xbbf8 | .rodata | `Failed to extract %s: decompression resulted in return code %d!` | - |
| 0xbc40 | 0xbc40 | .rodata | `Failed to extract %s: failed to open archive file!` | - |
| 0xbc78 | 0xbc78 | .rodata | `Failed to extract %s: failed to seek to the entry's data!` | - |
| 0xbcb8 | 0xbcb8 | .rodata | `Failed to extract %s: failed to allocate data buffer (%u bytes)!` | - |
| 0xbd00 | 0xbd00 | .rodata | `Failed to extract %s: failed to read data chunk!` | - |
| 0xbd38 | 0xbd38 | .rodata | `Failed to create symbolic link %s!` | - |
| 0xbd60 | 0xbd60 | .rodata | `Failed to extract %s: failed to open target file!` | - |
| 0xbd98 | 0xbd98 | .rodata | `Failed to extract %s: failed to allocate temporary buffer!` | - |
| 0xbdd8 | 0xbdd8 | .rodata | `Failed to extract %s: failed to write data chunk!` | - |
| 0xbe10 | 0xbe10 | .rodata | `Failed to seek to cookie position!` | - |
| 0xbee8 | 0xbee8 | .rodata | `Failed to load Python shared library '%s': %s` | - |
| 0xbf50 | 0xbf50 | .rodata | `Failed to import symbol %s from Python shared library: %s` | - |
| 0xbf90 | 0xbf90 | .rodata | `PyMarshal_ReadObjectFromString` | - |
| 0xc008 | 0xc008 | .rodata | `Failed to load Tcl shared library '%s': %s` | - |
| 0xc038 | 0xc038 | .rodata | `Failed to load Tk shared library '%s': %s` | - |
| 0xc068 | 0xc068 | .rodata | `Failed to import symbol %s from Tcl shared library: %s` | - |
| 0xc0a0 | 0xc0a0 | .rodata | `Failed to import symbol %s from Tk shared library: %s` | - |
| 0xc120 | 0xc120 | .rodata | `Failed to extract script from archive!` | - |
| 0xc178 | 0xc178 | .rodata | `Failed to unmarshal code object for %s` | - |
| 0xc1a0 | 0xc1a0 | .rodata | `Failed to execute script '%s' due to unhandled exception!` | - |
| 0xc240 | 0xc240 | .rodata | `Failed to create parent directory structure.` | - |
| 0xc270 | 0xc270 | .rodata | `Failed to remove temporary directory: %s` | - |

**Decoded strings:**

- reverse: `}w-z={HO/_` → `_/OH{=z-w}`

## 6. Relevant constants (with origin)

- `.rodata+0x0` (bytes, 2840 bytes, VA 0xb000): `01000200f0808080312e332e31006d616c6c6f6300726200667365656b006672…`
- `.rodata+0xb20` (bytes, 64 bytes, VA 0xbb20): `4661696c656420746f20657874726163742025733a20696e666c617465496e69…`
- `.rodata+0xb68` (bytes, 65 bytes, VA 0xbb68): `4661696c656420746f20657874726163742025733a206661696c656420746f20…`
- `.rodata+0xbb0` (bytes, 66 bytes, VA 0xbbb0): `4661696c656420746f20657874726163742025733a206661696c656420746f20…`
- `.rodata+0xbf8` (bytes, 64 bytes, VA 0xbbf8): `4661696c656420746f20657874726163742025733a206465636f6d7072657373…`
- `.rodata+0xcb8` (bytes, 65 bytes, VA 0xbcb8): `4661696c656420746f20657874726163742025733a206661696c656420746f20…`
- `.rodata+0xe98` (bytes, 242 bytes, VA 0xbe98): `50617468206f6620507974686f6e20736861726564206c696272617279202825…`
- `.rodata+0xf90` (bytes, 163 bytes, VA 0xbf90): `50794d61727368616c5f526561644f626a65637446726f6d537472696e670000…`
- `.rodata+0x1068` (bytes, 370 bytes, VA 0xc068): `4661696c656420746f20696d706f72742073796d626f6c2025732066726f6d20…`
- `.rodata+0x1218` (bytes, 129 bytes, VA 0xc218): `46696c6520616c726561647920657869737473206275742073686f756c64206e…`
- `.rodata+0x12a0` (bytes, 75 bytes, VA 0xc2a0): `436f756c64206e6f74206c6f6164205079496e7374616c6c6572277320656d62…`
- `.rodata+0x12f0` (bytes, 106 bytes, VA 0xc2f0): `436f756c64206e6f7420736964652d6c6f6164205079496e7374616c6c657227…`
- `.rodata+0x1360` (bytes, 81 bytes, VA 0xc360): `496e76616c69642076616c756520696e205f5059495f504152454e545f50524f…`
- `.rodata+0x13b8` (bytes, 203 bytes, VA 0xc3b8): `4661696c656420746f20736574205f5059495f504152454e545f50524f434553…`
- `.rodata+0x1488` (bytes, 97 bytes, VA 0xc488): `5f5059495f4150504c49434154494f4e5f484f4d455f44495220656e7669726f…`

## 7. Binary structure & protections

| Protection | Value |
|---|---|
| PIE | True |
| NX | True |
| Canary | True |
| RELRO | full |
| FORTIFY | True |
| Stripped | True |
| Static | False |
| Debug info | False |
| RWX segments | [] |

_For reversing, Stripped/Static/Debug-info/TLS-callbacks matter; NX, canary, RELRO, CFG are exploitation mitigations and can be ignored when reconstructing validation logic._

**Anomalies:**

- non-standard section pydata (---, entropy 7.995)
- high-entropy section pydata (7.995)

| Section | VA | Offset | Size | Perm | Entropy |
|---|---|---|---|---|---|
| .note.gnu.build-id | 0x350 | 0x350 | 36 | R-- | 4.192 |
| .interp | 0x374 | 0x374 | 28 | R-- | 3.941 |
| .gnu.hash | 0x390 | 0x390 | 48 | R-- | 2.984 |
| .dynsym | 0x3c0 | 0x3c0 | 2136 | R-- | 1.021 |
| .dynstr | 0xc18 | 0xc18 | 903 | R-- | 4.713 |
| .gnu.version | 0xfa0 | 0xfa0 | 178 | R-- | 1.671 |
| .gnu.version_r | 0x1058 | 0x1058 | 160 | R-- | 3.148 |
| .rela.dyn | 0x10f8 | 0x10f8 | 408 | R-- | 1.519 |
| .rela.plt | 0x1290 | 0x1290 | 1944 | R-- | 1.497 |
| .init | 0x2000 | 0x2000 | 23 | R-X | 3.915 |
| .plt | 0x2020 | 0x2020 | 1312 | R-X | 4.052 |
| .plt.got | 0x2540 | 0x2540 | 8 | R-X | 2.75 |
| .text | 0x2560 | 0x2560 | 34789 | R-X | 6.024 |
| .fini | 0xad48 | 0xad48 | 9 | R-X | 2.503 |
| .rodata | 0xb000 | 0xb000 | 9800 | R-- | 5.191 |
| .eh_frame_hdr | 0xd648 | 0xd648 | 764 | R-- | 4.769 |
| .eh_frame | 0xd948 | 0xd948 | 5308 | R-- | 5.15 |
| .note.gnu.property | 0xee08 | 0xee08 | 32 | R-- | 2.055 |
| .note.ABI-tag | 0xee28 | 0xee28 | 32 | R-- | 1.561 |
| .init_array | 0xfae0 | 0xfae0 | 8 | RW- | 1.061 |
| .fini_array | 0xfae8 | 0xfae8 | 8 | RW- | 1.061 |
| .data.rel.ro | 0xfaf0 | 0xfaf0 | 72 | RW- | 1.211 |
| .dynamic | 0xfb38 | 0xfb38 | 512 | RW- | 1.532 |
| .got | 0xfd38 | 0xfd38 | 712 | RW- | 1.769 |
| .data | 0x10000 | 0x10000 | 16 | RW- | 0.669 |
| .bss | 0x10020 | 0x10010 | 16560 | RW- | 0.0 |
| pydata | 0x0 | 0x10010 | 9245363 | --- | 7.995 |
| .shstrtab | 0x0 | 0x8e12c3 | 268 | --- | 4.24 |

## 8. Hypotheses

- **xor-single** (low): [pyinstaller-entry] Single-byte / repeating-key XOR
  - evidence: signal transform_xor=True
- **multi-layer** (low): [pyinstaller-entry] Multiple encoding layers
  - evidence: signal multi_transform=True
- **base64** (medium): [pyinstaller-entry] Base64 / Base32 / hex encoding
  - evidence: signal base_decoded=True
- **python-bytecode** (medium): [pyinstaller-entry] Python bytecode / PyInstaller
  - evidence: format pyc
- **xor-single** (low): Single-byte / repeating-key XOR
  - evidence: signal transform_xor=True
- **multi-layer** (low): Multiple encoding layers
  - evidence: signal multi_transform=True
- **password-compare** (low): Password comparison via libc compare
  - evidence: imports ['memcmp', 'strcmp', 'strncmp']
- **base64** (medium): Base64 / Base32 / hex encoding
  - evidence: signal base_decoded=True
- **python-bytecode** (medium): Python bytecode / PyInstaller
  - evidence: language ['python-pyinstaller']
- **stripped** (low): Stripped binary
  - evidence: stripped=True

## 9. Investigation methodology (decision log)

**1. activate elf_analysis** _(module elf_analysis, outcome: pending)_
- Discovered: ELF header (\x7fELF)
- Why it matters: ELF structure gives architecture, linking, symbols, imports and protections
- Evidence: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, Bu
- Expected: sections, imports (PLT map), protections, compiler & language indicators
- If it fails: use readelf -a / LIEF manually if pyelftools cannot parse a malformed header

**2. parse CArchive TOC, extract entry-point .pyc and PYZ modules without executing** _(module python_analysis, outcome: pending)_
- Discovered: PyInstaller markers (MEI cookie / pyi strings)
- Why it matters: The native file is only a bootloader: the real program is Python bytecode in an appended CArchive
- Evidence: python-pyinstaller
- Expected: the main script's bytecode/decompiled source
- If it fails: pyinstxtractor-ng; check the Python version and fix the pyc header

## 10. Module status

| Module | State | Time (s) | Note |
|---|---|---|---|
| identification | ok | 0.18 |  |
| elf_analysis | ok | 0.26 |  |
| packing_detection | ok | 0.09 |  |
| strings | ok | 1.57 |  |
| decode_strings | ok | 0.01 |  |
| data_blobs | ok |  |  |
| stack_strings | ok | 0.04 |  |
| pyinstaller | ok | 0.09 |  |
| flag_detection | ok | 0.09 |  |

## 11. Child investigations

- `/home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e12_pyinst/extracted_resources/pyinstaller/e12_pyinst.pyc` (pyinstaller-entry, pyc): category encoding, flags ['flag{py1nst4ll3r_k3y}'], top [('<module>', '0x1', 22.0), ('verify', '0x4', 6.24), ('<genexpr>', '0x7', 2.0)] → [report](/home/gautam/THM/AI/rev-toolkit/benchmarks/runs/eval_standard/e12_pyinst/children/e12_pyinst.pyc/report.md)

## 12. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e12_pyinst
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e12_pyinst
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e12_pyinst
checksec --output=json --file=/home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e12_pyinst
strings -a -t x -n 4 /home/gautam/THM/AI/rev-toolkit/sample_challenges/eval/e12_pyinst
```

## 13. Manual next steps

1. [e12_pyinst.pyc] No working decompiler for Python 3.14 on this system: read disassembly/e12_pyinst.pydis (xdis), or install pycdc (Decompyle++) / use pylingual offline copy.
2. [e12_pyinst.pyc] Read <module> @ 0x1 (score 22.0: mentions flag (1x); success message (1x); failure message (1x)). Ghidra: press G, enter 0x1. r2: `s 0x1; pdf`.
3. [e12_pyinst.pyc] Read verify @ 0x4 (score 6.24: base64 (2x)). Ghidra: press G, enter 0x4. r2: `s 0x4; pdf`.
4. [e12_pyinst.pyc] Read <genexpr> @ 0x7 (score 2.0: ). Ghidra: press G, enter 0x7. r2: `s 0x7; pdf`.
5. [e12_pyinst.pyc] [xor-single] Find the key (immediate in the loop, or derive from known prefix 'flag{' ^ ciphertext)
6. [e12_pyinst.pyc] [xor-single] Check key length by looking for i % N in the loop
7. [e12_pyinst.pyc] [multi-layer] Recover each layer in order; validate the pipeline forward on a known input
8. [e12_pyinst.pyc] [base64] Decode repeatedly – flags are sometimes nested several layers deep
9. [e12_pyinst.pyc] [python-bytecode] Extract archive, fix pyc header, decompile or read disassembly
10. Ghidra results unavailable – open the binary in the Ghidra GUI or run with --deep.
11. [xor-single] Find the key (immediate in the loop, or derive from known prefix 'flag{' ^ ciphertext)
12. [xor-single] Check key length by looking for i % N in the loop
13. [multi-layer] Recover each layer in order; validate the pipeline forward on a known input
14. [base64] Decode repeatedly – flags are sometimes nested several layers deep
15. [python-bytecode] Extract archive, fix pyc header, decompile or read disassembly
16. [password-compare] Find callers of the compare function (imports.csv / cross_references.json)
17. [password-compare] Determine what the second argument is built from (constant, decoded buffer, computed)
18. [stripped] main = first argument of __libc_start_main (rdi on x86-64)
19. [stripped] Navigate from success string xrefs

## 14. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
