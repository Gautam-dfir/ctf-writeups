# cruXipher: Pocketflag and Dropped as a Baby

Reproduced from the original challenge files on 25 October 2026. This package contains both inputs, three runnable Python scripts, recovered image evidence, and verification logs. The solver scripts compute the plaintext flags; neither final plaintext flag is embedded in a solver.

Run commands below from the extracted `cruxipher_writeups` directory on Linux x86_64 or WSL2. `file`, `readelf`, `objdump`, `strings`, `xxd`, and Python 3 are used. Only the image recovery script needs Pillow. If Pillow is missing:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install Pillow
```

Take screenshots from your own terminal and image viewer after running the commands. Keep the command, filename, and relevant result visible. The recovered PNGs supplied here are evidence images, not screenshots of a CTF platform accepting a submission.

## 1. Pocketflag

**Category:** reverse engineering. **Input:** `inputs/pocketflag`. **Goal:** recover the four-digit PIN and the real output.

### Step 1: Identify and fingerprint the binary

```bash
sha256sum inputs/pocketflag
file inputs/pocketflag
readelf -l inputs/pocketflag | rg -A1 'INTERP|interpreter'
```

SHA-256:

```text
93c2ce1fcd83be1a9b8c1075782b1a8d03bba55b4e714aef29b35f335792e4ce
```

It is a stripped, dynamically linked, little-endian ELF64 executable for x86_64. Its recorded interpreter is:

```text
/nix/store/h4wfwic161kxrr74jlzla5lsm28hgary-glibc-2.44-25/lib/ld-linux-x86-64.so.2
```

That interpreter path may be absent on Kali. The host's loader can run the original executable directly:

```bash
/lib64/ld-linux-x86-64.so.2 ./inputs/pocketflag 0000
```

![Screenshot P1: fingerprint](cruxipher_writeups/screenshots/P1_fingerprint.png)

**Screenshot P1:** capture the hash, `file` result, and requested interpreter. Caption: “The challenge is a stripped x86_64 ELF with a Nix-specific interpreter path.”

### Step 2: Check the input interface and misleading output

The argument is supplied on the command line. `main` begins at `0x401713`. It checks that there are exactly two arguments and that `argv[1]` has length four. It does not prompt for the PIN on standard input.

```bash
objdump -d -M intel --start-address=0x401713 --stop-address=0x40174b inputs/pocketflag
strings -a inputs/pocketflag | rg 'cruXipher|sigaction|syscall|strlen'
/lib64/ld-linux-x86-64.so.2 ./inputs/pocketflag 0000 | xxd -g 1
```

There is no plaintext flag in `strings`. A wrong four-character argument produces altered bytes, rather than a helpful “wrong PIN” message. No argument or a length other than four exits with status 1 and no output.

![Screenshot P2: input checks and misleading output](cruxipher_writeups/screenshots/P2_input_checks.png)

**Screenshot P2:** show the `argc`/length checks and the hexadecimal output for `0000`. Caption: “Four-character inputs reach the decoder, but incorrect checks poison its output.”

### Step 3: Simplify the obfuscated PIN checks

```bash
objdump -d -M intel --start-address=0x40179b --stop-address=0x4018b0 inputs/pocketflag
```

Let `a`, `b`, `c`, and `d` be the **ASCII byte values** of the four input characters. Recognize these identities inside the repeated OR/AND/subtract sequences:

```text
(x | y) - (x & y) = x ^ y
(x | y) - (x & y) + 2*(x & y) = x + y
```

The checks reduce to:

| Comparison address | Simplified check |
|---|---|
| `0x4017bf` | `a + d == 0x68` (104) |
| `0x401806` | `b ^ c == 3` |
| `0x40184d` | `a ^ b == 1` |
| `0x40187e` | `c == 0x34` (ASCII `4`) |

A failed check changes a global poison byte at `0x40406c`, which later affects the decoding. These equations concern ASCII bytes: the sum check is not the arithmetic sum of the visible digits.

Solve them from the last equation upward:

```text
c = 0x34 = 52                         -> '4'
b = c ^ 3 = 52 ^ 3 = 55              -> '7'
a = b ^ 1 = 55 ^ 1 = 54              -> '6'
d = 104 - a = 104 - 54 = 50          -> '2'

PIN = 6742
```

![Screenshot P3: PIN comparisons and solution](cruxipher_writeups/screenshots/P3_pin_equations.png)

**Screenshot P3:** show the four comparison instructions and the equation solution. In Ghidra, import the ELF, run analysis, press `G`, and go to `0x401713` for main, then `0x40179b` for the PIN checks. The address column and constants `0x68`, `3`, `1`, and `0x34` should be visible.

### Step 4: Find the signal-based decoder

```bash
readelf -x .init_array inputs/pocketflag
objdump -d -M intel --start-address=0x401670 --stop-address=0x4016bd inputs/pocketflag
xxd -g 1 -s 0x1957 -l 9 inputs/pocketflag
```

The constructor at `0x4014fa` is referenced by `.init_array`. It installs the handler at `0x401176` using `sigaction` for signal 5, `SIGTRAP`. The relevant registration call is at `0x4016b5`.

At file offset `0x1957` / virtual address `0x401957`, the bytes are:

```text
cc a1 17 cc b4 05 cc f0 07
```

Each `cc` is an `int3`. The handler reads the two bytes after the trap as a small virtual-machine instruction, updates the saved instruction pointer, and resumes. A normal linear disassembly treats those bytes as ordinary x86 instructions and displays misleading instruction boundaries.

| Bytes after `int3` | Handler behavior |
|---|---|
| `a1 17` | XOR the current encrypted byte using a key and its index |
| `b4 05` | Subtract another key-derived byte |
| `f0 07` | Increment the index and repeat through 26 bytes; otherwise exit the trap program |

The binary also decodes `/proc/self/status` from XOR-`0x5a` bytes to check tracing, checks for breakpoint bytes, and uses `rdtsc` timing checks. These checks alter the poison state. The normal native run below lets the program handle its own traps.

![Screenshot P4: SIGTRAP setup and trap bytes](cruxipher_writeups/screenshots/P4_sigtrap_setup.png)

**Screenshot P4:** show the handler address, signal value `5`, `sigaction` call, and the nine trap-program bytes. Caption: “The apparent junk instruction stream is interpreted by the SIGTRAP handler.”

### Step 5: Reproduce the byte decoding

The 26 encrypted bytes start at virtual address `0x404040`, which maps to file offset `0x3040`:

```bash
objdump -s -j .data inputs/pocketflag
```

```text
e4 9a 9c f2 e2 9c e5 eb 9d ab e1 d0 d5 a1 a6 d5
e3 ac e8 d5 d5 c3 da ee fb bd
```

For the correct input, the poison state remains zero. Simplifying the key calculations gives:

```text
K1 = ((a ^ 0x15) + (b ^ 0x2a)) & 0xff = 0x40
K2 = ((c ^ 0x4c) - (d ^ 0x11)) & 0xff = 0x55
```

For byte index `i`, the handler's two operations become:

```python
plain[i] = ((encrypted[i] ^ ((0x40 + 0x17 + i) & 0xff)) - (0x55 ^ 0x05)) & 0xff
# equivalently:
plain[i] = ((encrypted[i] ^ ((0x57 + i) & 0xff)) - 0x50) & 0xff
```

Run the supplied solver. It reads the buffer from the ELF's load segments, derives the PIN and keys, and decodes the bytes:

```bash
python3 solve_pocketflag.py inputs/pocketflag
```

![Screenshot P5: solver output](cruxipher_writeups/screenshots/P5_solver_output.png)

**Screenshot P5:** capture the PIN, ASCII values, `K1=0x40`, `K2=0x55`, trap bytes, encrypted-buffer address, and static decoded flag. Caption: “The simplified checks and trap operations recover the PIN and plaintext from the ELF.”

### Step 6: Verify with the original program

```bash
/lib64/ld-linux-x86-64.so.2 ./inputs/pocketflag 6742
```

Actual output:

```text
cruXipher{0bfusc4t1on_g0D}
```

The solver can also compare its independently decoded bytes with a native execution:

```bash
python3 solve_pocketflag.py inputs/pocketflag --native
```

Its final verification line is:

```text
Native matches static decode: True
```

![Screenshot P6: native run prints the flag](cruxipher_writeups/screenshots/P6_native_flag.png)

**Screenshot P6, essential final proof:** take a screenshot of the direct loader command with PIN `6742` and the flag printed beneath it. Include the solver's matching result if it fits. This verifies the answer using the original binary without patching it.

**Recovered flag:** `cruXipher{0bfusc4t1on_g0D}`

## 2. Dropped as a Baby

**Category:** image/file forensics and cryptography. **Input:** `inputs/dropped-as-a-baby.zip`.

### Step 1: Inspect the archive and damaged images

```bash
sha256sum inputs/dropped-as-a-baby.zip
unzip -l inputs/dropped-as-a-baby.zip
python3 recover_baby.py inputs/dropped-as-a-baby.zip --inspect-only
```

Archive SHA-256:

```text
3d81ff723d40a351ed4ade35075dbc2ec3e96131d2ef40187b333caf556778bc
```

The ZIP itself opens normally. It contains 14 PNG-named files. The problems are inside the image files: damaged signatures, inconsistent IHDR fields, incorrect CRCs, and some trailing data. All 14 concatenated IDAT streams decompress successfully with their zlib checksums intact.

![Screenshot B1: ZIP listing and hash](cruxipher_writeups/screenshots/B1_zip_listing.png)

**Screenshot B1:** show the ZIP listing with all 14 files and the hash. Caption: “The archive is readable; the contained PNG structures are damaged.”

### Step 2: Identify which PNG structures need repair

A PNG begins with this eight-byte signature:

```text
89 50 4e 47 0d 0a 1a 0a
```

Each chunk has a big-endian length, four-byte type, payload, and CRC32 over `type + payload`. IHDR contains width, height, bit depth, color type, compression, filter method, and interlace method.

The inspection script walks the chunk lengths even when the signature is damaged, checks each CRC, concatenates **all IDAT payloads in file order**, and decompresses them. It does not assume that the first IDAT is the whole image.

Examples of observed faults:

| File | Observed header issue | Recovered dimensions |
|---|---|---|
| `dat_0a37fc.png` | Header says `400x300`; its RGB scanline data fits `300x400` | `300x400` |
| `dat_0a62c9.png` | Bad signature; depth/compression/filter/interlace fields need correction | `400x300` |
| `dat_d61266.png` | Header width is `347`, depth is `1`, color type is `0` | `300x400` |
| `dat_f265f5.png` | Bad signature and IHDR CRC | `400x300` |

A matching stored CRC does not establish that the header fields describe the image correctly. Some incorrect headers have internally matching CRCs.

![Screenshot B2: inspection table](cruxipher_writeups/screenshots/B2_inspection_table.png)

**Screenshot B2:** run `--inspect-only` and capture its table. Keep the old IHDR tuple, raw byte count, recovered dimensions, bad-CRC counts, and final zlib-validation message visible.

### Step 3: Infer the real scanline layout

The dominant dimensions in the headers are 300 and 400. Test both orientations as 8-bit RGB, three bytes per pixel, with one filter byte per row:

```text
300x400: 400 * (1 + 300*3) = 360400 raw bytes
400x300: 300 * (1 + 400*3) = 360300 raw bytes
```

Every file matches one of these layouts. Every corresponding row begins with filter byte `0`, so each row is an unfiltered RGB scanline. This checks the inferred dimensions against the decompressed data.

| Repaired size | Files |
|---|---|
| `300x400` | `dat_0a37fc.png`, `dat_123b9f.png`, `dat_5478e3.png`, `dat_673556.png`, `dat_b0e2bd.png`, `dat_c6e7de.png`, `dat_cd4d31.png`, `dat_d61266.png` |
| `400x300` | `dat_0a62c9.png`, `dat_634fa9.png`, `dat_cd73f6.png`, `dat_d31cf3.png`, `dat_eb660e.png`, `dat_f265f5.png` |

### Step 4: Rebuild valid PNG containers

```bash
python3 recover_baby.py inputs/dropped-as-a-baby.zip --out baby_recovered
```

The script rebuilds each PNG as:

```text
correct signature
IHDR: inferred width and height, depth=8, color=2, compression=0, filter=0, interlace=0
IDAT: the original concatenated compressed bytes
IEND
```

It recalculates each written chunk's CRC32. The original compressed pixel stream is preserved. Ancillary chunks and bytes after IEND are omitted from this clean reconstruction. The script then opens the repaired image with Pillow and verifies its RGB pixels against the decompressed scanlines.

Outputs include `originals/`, `repaired/`, `repair_report.csv`, and `repaired_contact_sheet.png`.

Compare the beginning of a damaged image and its repair:

```bash
xxd -g 1 -l 33 baby_recovered/originals/dat_d61266.png
xxd -g 1 -l 33 baby_recovered/repaired/dat_d61266.png
xdg-open baby_recovered/repaired/dat_d61266.png
```

![Screenshot B3: original and repaired IHDR bytes](cruxipher_writeups/screenshots/B3_header_repair.png)

**Screenshot B3:** capture the original/repaired header comparison and the successfully opened repaired image. The width changes from `0x015b` (347) to `0x012c` (300), and the final IHDR fields become `08 02 00 00 00`.

### Step 5: Orient the text fragments

```bash
xdg-open baby_recovered/repaired_contact_sheet.png
```

The repaired images contain fragments of yellow lettering on a noisy background. Rotate and reflect them until the letters are upright, then match the strokes across neighboring edges. The following is the exact **readable montage** used in this reproduction. All 14 files are repaired; these 12 are sufficient to read the complete ciphertext. `dat_123b9f.png` and `dat_634fa9.png` remain available in `repaired/`.

Apply each reflection **before** its rotation. `mirror` means a left-right reflection; `flip` means a top-bottom reflection. Angles are counterclockwise, matching Pillow's `rotate(angle, expand=True)`.

| Montage row | Column 1 | Column 2 | Column 3 | Column 4 |
|---|---|---|---|---|
| 1 | `c6e7de`: mirror, 270° | `0a62c9`: 180° | `eb660e`: 0° | `f265f5`: 0° |
| 2 | `673556`: mirror, 270° | `0a37fc`: 90° | `d31cf3`: flip, 0° | `d61266`: 270° |
| 3 | `cd4d31`: mirror, 270° | `5478e3`: 270° | `b0e2bd`: 270° | `cd73f6`: 0° |

Each table identifier stands for `dat_<identifier>.png`. Each transformed piece is `400x300`. The raw montage is `1600x900`. The separate `text_readable.png` preview changes its aspect ratio to `2000x400` to make the narrow lettering easier to read. This is a documented text-recovery montage; the archive does not supply an original layout manifest.

The reconstruction code and exact map are in `recover_baby.py` and `baby_recovered/montage_map.csv`.

![Screenshot B4: contact sheet](cruxipher_writeups/screenshots/B4_contact_sheet.png)

**Screenshot B4:** capture the contact sheet with filenames visible. Caption: “Repair reveals rotated and reflected fragments of the same encrypted text.”

![Screenshot B5: recovered ciphertext](cruxipher_writeups/screenshots/B5_text_readable.png)

**Screenshot B5, essential image proof:** open the recovered text preview:

```bash
xdg-open baby_recovered/text_readable.png
```

Fit the complete line into the viewer. Keep the opening prefix, body, and closing brace visible. Transcribe the image as:

```text
jvuAiroiy{xh1v_1m4il_q1nl7_h4y3_4_c0pjyzw1oq}
```

This transcription is read from the recovered pixels. The decryption script takes it as an explicit argument; it does not pretend to perform OCR.

### Step 6: Derive the Vigenere key from the known prefix

The expected plaintext prefix is `cruXipher`. Compare its letters with the image's encrypted prefix using `A=0, ..., Z=25` and subtract modulo 26:

```text
Cipher:    j v u A i r o i y
Plain:     c r u X i p h e r
Key chars: h e a d a c h e h
```

The shortest repeating key consistent with those nine letters is `headache`; the ninth `h` begins its next repetition. Treat this as a candidate key and test it on the entire image string.

Only alphabetic characters consume a key character. Digits, underscores, and braces are copied unchanged. Preserve letter case. Advancing the key across every character gives the wrong result for this ciphertext.

### Step 7: Decrypt and verify the recovered text

```bash
python3 decrypt_baby.py 'jvuAiroiy{xh1v_1m4il_q1nl7_h4y3_4_c0pjyzw1oq}'
```

Actual output:

```text
Ciphertext: jvuAiroiy{xh1v_1m4il_q1nl7_h4y3_4_c0pjyzw1oq}
Known prefix: cruXipher
Recovered key fragment: headacheh
Shortest consistent repeating key: headache
Plaintext: cruXipher{th1s_1m4ge_m1gh7_h4v3_4_c0ncuss1on}
Re-encryption matches ciphertext: True
```

The image supplies the ciphertext, the known prefix supplies a candidate repeating key, and the full decryption produces readable text. Re-encrypting that plaintext reproduces the exact image transcription.

![Screenshot B6: decryption and re-encryption check](cruxipher_writeups/screenshots/B6_decrypt.png)

**Screenshot B6, essential final proof:** capture the decryption command, `headacheh`, the repeating key, plaintext flag, and successful re-encryption check together. Pair it with B5 so the input to the decoder is independently visible in the image.

**Recovered flag:** `cruXipher{th1s_1m4ge_m1gh7_h4v3_4_c0ncuss1on}`

## Screenshot checklist

| ID | What to capture | What it establishes |
|---|---|---|
| P1 | `file`, SHA-256, ELF interpreter | Correct original input and platform |
| P2 | Length checks and wrong-PIN output | Input format and poisoned output |
| P3 | Four comparison instructions and ASCII equations | Derivation of PIN `6742` |
| P4 | `sigaction(SIGTRAP)` setup and trap bytes | Hidden decoding mechanism |
| P5 | Solver's PIN, keys, buffer, decoded flag | Static decoding from the ELF |
| P6 | Original binary run with `6742` and printed flag | Native reproduction of Pocketflag |
| B1 | ZIP listing and hash | Original 14-image input |
| B2 | Inspection table and zlib-validation message | Container/header damage with recoverable pixels |
| B3 | Original/repaired IHDR bytes and opened image | Correct repair |
| B4 | Contact sheet with filenames | Recovered fragments and orientation problem |
| B5 | Full ciphertext in the recovered image | Pixel evidence for the encrypted string |
| B6 | Key derivation, plaintext, and re-encryption match | Complete cryptographic recovery |

If you need a shorter writeup, use P1, P3, P4, P6 and B1, B2, B5, B6. If the CTF platform is available to you, add your own accepted-submission screenshot as separate evidence; no platform acceptance is claimed by these local results.
