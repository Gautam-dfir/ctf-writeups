# cruXipher CTF – Writeups

| # | Challenge | Category | Flag |
|---|---|---|---|
| 1 | Pocketflag | Reverse engineering | `cruXipher{0bfusc4t1on_g0D}` |
| 2 | Dropped as a Baby | Forensics / Crypto | `cruXipher{th1s_1m4ge_m1gh7_h4v3_4_c0ncuss1on}` |
| 3 | Minecraft Seed | Misc / OSINT | `cruXipher{123321}` |
| 4 | buncharandoms | Misc / Forensics | `cruXipher{1_l0v3_3x1f_m3t4dat4}` |
| 5 | Boxy Proxy | Crypto / Web | `cruXipher{som4h4W_b4tt4r_th4n_eMud4ra}` |
| 6 | mlg | Binary exploitation | `cruXipher{mIg_n0_$C0p3_G3t_rek7_m8}` |

## Repository layout

```text
cruxcipher_writeup/
├── writeup.md                 this file
├── images/                    screenshots and challenge images
│   └── misc/                  images for the Misc challenges
├── inputs/                    challenge files used in this writeup
│   ├── pocketflag
│   ├── dropped-as-a-baby.zip
│   ├── buncharandoms/         buncharandoms.zip and its output_pixels/ tiles
│   └── mlg/chall
├── baby_recovered/            repaired PNGs and text montage for Dropped as a Baby
└── scripts/                   solvers
```

Run the scripts from the top of this directory. Only `recover_baby.py` needs Pillow.

---

## 1. Pocketflag

**Category:** reverse engineering. **Input:** `inputs/pocketflag`. **Goal:** recover the four-digit PIN and the program's real output.

### Step 1 – Identify and fingerprint the binary

```bash
sha256sum inputs/pocketflag
file inputs/pocketflag
readelf -l inputs/pocketflag | rg -A1 'INTERP|interpreter'
```

SHA-256: `93c2ce1fcd83be1a9b8c1075782b1a8d03bba55b4e714aef29b35f335792e4ce`

It is a stripped, dynamically linked, little-endian ELF64 executable for x86_64. Its recorded interpreter is a Nix store path, which may not exist on other systems. Run it through the host loader instead:

```bash
/lib64/ld-linux-x86-64.so.2 ./inputs/pocketflag 0000
```

![Fingerprint of the binary](images/P1_fingerprint.png)

*Figure 1: Hash, file type, and requested interpreter.*

### Step 2 – Check the input interface

The PIN is passed as a command-line argument. `main` starts at `0x401713`, checks that there are exactly two arguments, and checks that `argv[1]` has length four. It does not read the PIN from standard input. Wrong four-character inputs do not print a "wrong PIN" message: the decoder runs with altered state, which produces unreadable output.

```bash
objdump -d -M intel --start-address=0x401713 --stop-address=0x40174b inputs/pocketflag
strings -a inputs/pocketflag | rg 'cruXipher|sigaction|syscall|strlen'
/lib64/ld-linux-x86-64.so.2 ./inputs/pocketflag 0000 | xxd -g 1
```

![Argument checks and output for a wrong PIN](images/P2_input_checks.png)

*Figure 2: The argument-length checks and the poisoned output for `0000`.*

### Step 3 – Simplify the PIN checks

```bash
objdump -d -M intel --start-address=0x40179b --stop-address=0x4018b0 inputs/pocketflag | rg 'cmp'
```

Let `a`, `b`, `c`, and `d` be the **ASCII byte values** of the four input characters. The repeated OR/AND/subtract sequences reduce to these identities:

```text
(x | y) - (x & y)                = x ^ y
(x | y) - (x & y) + 2*(x & y)    = x + y
```

The four comparisons then become:

| Address | Check |
|---|---|
| `0x4017bf` | `a + d == 0x68` (104) |
| `0x401806` | `b ^ c == 3` |
| `0x40184d` | `a ^ b == 1` |
| `0x40187e` | `c == 0x34` (ASCII `4`) |

Solve them from the last equation upward:

```text
c = 0x34 = 52                    -> '4'
b = c ^ 3 = 52 ^ 3 = 55          -> '7'
a = b ^ 1 = 55 ^ 1 = 54          -> '6'
d = 104 - a = 104 - 54 = 50      -> '2'

PIN = 6742
```

![PIN comparisons and solution](images/P3_pin_equations.png)

*Figure 3: The four comparison instructions and the solved PIN.*

### Step 4 – Find the SIGTRAP decoder

```bash
readelf -x .init_array inputs/pocketflag
objdump -d -M intel --start-address=0x401670 --stop-address=0x4016bd inputs/pocketflag
xxd -g 1 -s 0x1957 -l 9 inputs/pocketflag
```

The constructor at `0x4014fa` is listed in `.init_array`. It installs a handler at `0x401176` with `sigaction` for signal 5 (`SIGTRAP`). The bytes at `0x401957` are:

```text
cc a1 17 cc b4 05 cc f0 07
```

Each `cc` is an `int3`. The handler reads the two bytes after each trap as a small instruction for a tiny virtual machine:

| Bytes after `int3` | Handler behaviour |
|---|---|
| `a1 17` | XOR the current encrypted byte with a key-derived value |
| `b4 05` | Subtract another key-derived value |
| `f0 07` | Advance the index and repeat for 26 bytes, then exit the trap program |

A linear disassembly treats those bytes as ordinary x86 instructions, so its instruction boundaries are misleading. The binary also has anti-debugging checks (`/proc/self/status`, breakpoint scanning, `rdtsc` timing). They alter the poison state, which is why the native run in Step 6 is the trustworthy result.

![SIGTRAP setup and trap bytes](images/P4_sigtrap_setup.png)

*Figure 4: The `sigaction(SIGTRAP)` registration and the nine trap-program bytes.*

### Step 5 – Reproduce the decoding

The 26 encrypted bytes are at virtual address `0x404040`, which maps to file offset `0x3040`:

```text
e4 9a 9c f2 e2 9c e5 eb 9d ab e1 d0 d5 a1 a6 d5
e3 ac e8 d5 d5 c3 da ee fb bd
```

For the correct PIN the poison state stays zero, and the two key values are:

```text
K1 = ((a ^ 0x15) + (b ^ 0x2a)) & 0xff = 0x40
K2 = ((c ^ 0x4c) - (d ^ 0x11)) & 0xff = 0x55
```

For byte index `i` the two handler operations combine to:

```python
plain[i] = (((encrypted[i] ^ ((0x57 + i) & 0xff)) - 0x50) & 0xff)
```

Run the solver. It reads the ELF's load segments, derives the PIN and keys, and decodes the buffer statically:

```bash
python3 scripts/solve_pocketflag.py inputs/pocketflag
```

![Solver output](images/P5_solver_output.png)

*Figure 5: PIN, ASCII values, keys, trap bytes, buffer address, and the static decode.*

### Step 6 – Verify with the original program

```bash
/lib64/ld-linux-x86-64.so.2 ./inputs/pocketflag 6742
python3 -I scripts/solve_pocketflag.py inputs/pocketflag --native | tail -2
```

Output:

```text
cruXipher{0bfusc4t1on_g0D}
Native matches static decode: True
```

![Native run prints the flag](images/P6_native_flag.png)

*Figure 6: The original binary, run with PIN `6742`, prints the flag.*

### Flag

```
cruXipher{0bfusc4t1on_g0D}
```

---

## 2. Dropped as a Baby

**Category:** forensics and cryptography. **Input:** `inputs/dropped-as-a-baby.zip`.

### Step 1 – Inspect the archive

```bash
sha256sum inputs/dropped-as-a-baby.zip
unzip -l inputs/dropped-as-a-baby.zip
python3 -I scripts/recover_baby.py inputs/dropped-as-a-baby.zip --inspect-only
```

SHA-256: `3d81ff723d40a351ed4ade35075dbc2ec3e96131d2ef40187b333caf556778bc`

The ZIP opens normally and contains 14 PNG-named files. The damage is inside the images: broken signatures, inconsistent IHDR fields, bad CRCs, and trailing data. All 14 concatenated IDAT streams still decompress with valid zlib checksums.

![ZIP listing](images/B1_zip_listing.png)

*Figure 7: The archive listing and its hash.*

### Step 2 – Identify the damaged structures

A PNG starts with the eight-byte signature `89 50 4e 47 0d 0a 1a 0a`. Each chunk has a big-endian length, a four-byte type, a payload, and a CRC32 over the type and payload. The inspection script walks the chunks even when the signature is damaged, checks every CRC, concatenates **all** IDAT payloads in file order, and decompresses them.

| File | Header problem | Recovered size |
|---|---|---|
| `dat_0a37fc.png` | Header says `400x300`; the scanline data fits `300x400` | `300x400` |
| `dat_0a62c9.png` | Bad signature; depth, compression, filter, and interlace fields need correction | `400x300` |
| `dat_d61266.png` | Header width is `347`, bit depth `1`, colour type `0` | `300x400` |
| `dat_f265f5.png` | Bad signature and IHDR CRC | `400x300` |

A matching CRC does not prove that the header describes the image correctly: some wrong headers have internally consistent CRCs.

![Inspection table](images/B2_inspection_table.png)

*Figure 8: Old IHDR values, raw byte counts, recovered dimensions, CRC errors, and the zlib check.*

### Step 3 – Infer the scanline layout

The dominant dimensions are 300 and 400. Test both orientations as 8-bit RGB with one filter byte per row:

```text
300x400: 400 * (1 + 300*3) = 360400 raw bytes
400x300: 300 * (1 + 400*3) = 360300 raw bytes
```

Every file matches exactly one layout, and every row starts with filter byte `0`, so each row is an unfiltered RGB scanline.

| Repaired size | Files |
|---|---|
| `300x400` | `dat_0a37fc`, `dat_123b9f`, `dat_5478e3`, `dat_673556`, `dat_b0e2bd`, `dat_c6e7de`, `dat_cd4d31`, `dat_d61266` |
| `400x300` | `dat_0a62c9`, `dat_634fa9`, `dat_cd73f6`, `dat_d31cf3`, `dat_eb660e`, `dat_f265f5` |

### Step 4 – Rebuild valid PNG files

```bash
python3 -I scripts/recover_baby.py inputs/dropped-as-a-baby.zip --out baby_recovered
xxd -g 1 -l 33 baby_recovered/originals/dat_d61266.png
xxd -g 1 -l 33 baby_recovered/repaired/dat_d61266.png
```

Each file is rebuilt as a correct signature, an IHDR with the inferred size (8-bit, RGB, no compression, no filter, no interlace), the original concatenated IDAT bytes, and an IEND chunk. The script recalculates CRCs and checks that the repaired image's pixels match the decompressed scanlines.

The width of `dat_d61266.png` changes from `0x015b` (347) to `0x012c` (300), and the final IHDR bytes become `08 02 00 00 00`.

![Original and repaired headers](images/B3_header_repair.png)

*Figure 9: The original and repaired headers of `dat_d61266.png`, and the Pillow check that opens the repaired file.*

### Step 5 – Orient the text fragments

```bash
display baby_recovered/repaired_contact_sheet.png
```

![Contact sheet of the repaired images](images/B4_contact_sheet.png)

*Figure 10: All 14 repaired images. The fragments of yellow lettering are rotated and reflected.*

The text is split across 12 tiles. Each tile needs a reflection (applied first) and a counterclockwise rotation:

| Row | Column 1 | Column 2 | Column 3 | Column 4 |
|---|---|---|---|---|
| 1 | `c6e7de`: mirror, 270° | `0a62c9`: 180° | `eb660e`: 0° | `f265f5`: 0° |
| 2 | `673556`: mirror, 270° | `0a37fc`: 90° | `d31cf3`: flip, 0° | `d61266`: 270° |
| 3 | `cd4d31`: mirror, 270° | `5478e3`: 270° | `b0e2bd`: 270° | `cd73f6`: 0° |

"Mirror" is a left-right reflection and "flip" is a top-bottom reflection. The montage map is in `baby_recovered/montage_map.csv`, and the builder is in `scripts/recover_baby.py`. The readable preview is:

![Readable ciphertext](images/B5_text_readable.png)

*Figure 11: The reconstructed ciphertext line, with the opening prefix and the closing brace visible.*

Transcribed from the image:

```text
jvuAiroiy{xh1v_1m4il_q1nl7_h4y3_4_c0pjyzw1oq}
```

### Step 6 – Derive the Vigenère key from the known prefix

The flag format begins with `cruXipher`. Using `A=0 … Z=25` and subtracting modulo 26:

```text
Cipher:    j v u A i r o i y
Plain:     c r u X i p h e r
Key chars: h e a d a c h e h
```

The shortest repeating key consistent with these nine letters is `headache`. Only alphabetic characters consume a key letter; digits, underscores, and braces are copied through, and case is preserved.

### Step 7 – Decrypt and verify

```bash
python3 -I scripts/decrypt_baby.py 'jvuAiroiy{xh1v_1m4il_q1nl7_h4y3_4_c0pjyzw1oq}'
```

```text
Ciphertext: jvuAiroiy{xh1v_1m4il_q1nl7_h4y3_4_c0pjyzw1oq}
Known prefix: cruXipher
Recovered key fragment: headacheh
Shortest consistent repeating key: headache
Plaintext: cruXipher{th1s_1m4ge_m1gh7_h4v3_4_c0ncuss1on}
Re-encryption matches ciphertext: True
```

![Decryption and re-encryption check](images/B6_decrypt.png)

*Figure 12: The decryption, the recovered key, the plaintext, and the re-encryption check.*

### Flag

```
cruXipher{th1s_1m4ge_m1gh7_h4v3_4_c0ncuss1on}
```

---

## 3. Minecraft Seed

**Category:** Misc / OSINT.

### Description

> Your friend finds a video uploaded on YouTube with a Minecraft world and wants to know the seed. All he knows is that it's between 100k and 150k. Submit the flag in the format `cruXipher{seed}`.

Five screenshots from the video are provided (`images.zip`).

### Step 1 – Read the debug screens

All five screenshots have the F3 debug screen open. It shows:

- Version: **Minecraft 1.21.3 (vanilla)**, Java Edition
- `XYZ` / `Block`: player coordinates
- `Chunk`: the chunk the player is in
- `Targeted Block`: the block under the crosshair

![Desert pyramid with F3 open](images/misc/image4_pyramid.png)

| Screenshot | Structure | Chunk | Notes |
|---|---|---|---|
| image4.png | Desert pyramid | -120, 5 | Targeted block `-1914, 70, 85` (sandstone) |
| image5.png | Jungle temple | -274, 1 | Targeted block `-4367, 72, 36` (mossy cobblestone) |
| image2.png | Woodland mansion (on the roof) | 182, -293 | Player at `2922, 110, -4677` |
| image3.png | Stronghold (end portal) | -123, 2 | Not used: depends on biomes |
| image.png | Dark forest | -31, -4 | Not used |

![Jungle temple](images/misc/challenge_image5.png)
![Woodland mansion roof](images/misc/challenge_image2.png)

### Step 2 – Why brute force works

In Java Edition, desert pyramids, jungle temples, and woodland mansions are placed by `RandomSpreadStructurePlacement`. Their chunk positions depend **only** on the world seed, the region, and a fixed salt per structure. Terrain and biome generation are not needed, so every seed from 100000 to 150000 can be checked in seconds.

The start chunk is chosen as follows:

1. The world is split into regions of `spacing × spacing` chunks.
2. For region `(rX, rZ)`, `java.util.Random` is seeded with `rX * 341873128712 + rZ * 132897987541 + worldSeed + salt`.
3. The offset inside the region is `nextInt(spacing - separation)` for X and Z. Mansions use a triangular spread: the average of two `nextInt` calls.

| Structure | Spacing | Separation | Salt |
|---|---|---|---|
| Desert pyramid | 32 | 8 | 14357617 |
| Jungle temple | 32 | 8 | 14357619 |
| Woodland mansion | 80 | 20 | 10387319 (triangular) |

### Step 3 – Brute force

Script: [`scripts/seed_bruteforce.py`](scripts/seed_bruteforce.py)

```python
def structure_chunk(seed, cx, cz, spacing, separation, salt, triangular=False):
    rx, rz = cx // spacing, cz // spacing
    s = rx * 341873128712 + rz * 132897987541 + seed + salt
    s = (s ^ 0x5DEECE66D) & ((1 << 48) - 1)        # java Random setSeed
    n = spacing - separation
    if triangular:
        s, a = next_int(s, n); s, b = next_int(s, n); ox = (a + b) // 2
        s, a = next_int(s, n); s, b = next_int(s, n); oz = (a + b) // 2
    else:
        s, ox = next_int(s, n); s, oz = next_int(s, n)
    return rx * spacing + ox, rz * spacing + oz
```

**Pass 1.** Keep seeds where the pyramid and the jungle temple both land within one chunk of the observed positions. The tolerance covers the player standing in a neighbouring chunk. This leaves **19 candidates**.

**Pass 2.** Narrow the list:

- The pyramid is 21×21 blocks, built from the corner of its start chunk. The targeted block `(-1914, 85)` only fits if the start chunk is exactly **(-120, 5)**.
- The mansion is large, so the player on its roof can be a few chunks from its start chunk. Allow up to four chunks.

Only one seed passes both checks:

![Brute-force output](images/misc/seed_bruteforce_output.png)

Seed **123321** gives a pyramid at `(-120, 5)`, a temple at `(-273, 2)`, and a mansion at `(182, -289)`, four chunks from the player on the roof.

### Flag

```
cruXipher{123321}
```

---

## 4. buncharandoms

**Category:** Misc / Forensics.

### Description

> No cats were harmed during the naming of these files.

We are given `buncharandoms.zip`.

### Step 1 – Look at the files

Unzipping gives `output_pixels/` with **841** JPEG files with random names.

```bash
ls inputs/buncharandoms/output_pixels | wc -l     # 841
file inputs/buncharandoms/output_pixels/*.jpg | head -8
```

![File output](images/misc/file_output.png)

Every file is a 10×10 JPEG with an Exif block. The buncharandoms archive is also kept under `inputs/buncharandoms/`. 841 = 29 × 29, which is exactly the size of a version 3 QR code. Each file is one module of a 29×29 grid. The file names are random, so the order must be stored elsewhere.

### Step 2 – Check the EXIF metadata

```bash
exiftool inputs/buncharandoms/output_pixels/CQJCFPKWQaUSrL.jpg
```

![exiftool output](images/misc/exiftool.png)

The only useful tag is **User Comment**, which mixes a word with digits:

| UserComment | Digits only → index |
|---|---|
| `789elfin` | 789 |
| `34rot9ten` | 349 |
| `4enter66` | 466 |
| `ra1mpan5t1` | 151 |

Stripping the letters gives a number for each tile. The numbers run from **1 to 841** with no repeats, and each one is the tile's position in the grid.

### Step 3 – Rebuild the image

Script: [`scripts/assemble_qr.py`](scripts/assemble_qr.py)

```python
for f in glob.glob("inputs/buncharandoms/output_pixels/*.jpg"):
    comment = Image.open(f).getexif().get_ifd(0x8769)[0x9286][8:].decode()  # UserComment
    k = int(re.sub(r"\D", "", comment)) - 1          # 1-based index
    img.paste(Image.open(f), ((k % 29) * 10, (k // 29) * 10))
```

```bash
python3 scripts/assemble_qr.py inputs/buncharandoms/output_pixels/
```

Each tile goes to column `(index-1) % 29` and row `(index-1) // 29`. The result is a QR code:

![Reassembled QR code](images/misc/reassembled_qr.png)

### Step 4 – Decode

Scanning the QR code gives a Base64 string:

```
Y3J1WGlwaGVyezFfbDB2M18zeDFmX20zdDRkYXQ0fQ==
```

![QR scan result](images/misc/qr_scan.png)

```bash
echo Y3J1WGlwaGVyezFfbDB2M18zeDFmX20zdDRkYXQ0fQ== | base64 -d
cruXipher{1_l0v3_3x1f_m3t4dat4}
```

### Flag

```
cruXipher{1_l0v3_3x1f_m3t4dat4}
```

---

## 5. Boxy Proxy

**Category:** Crypto / Web.
**Challenge URL:** `https://proxy.cruxipher.crux-bphc.com/`
**Given file:** `ca_cert.pem` (the pre-established CA certificate).

### Step 1 – Recon

The site is "Boxy Proxy" from "Authstorm". Its description reads: *"Custom minimal proxy protocol that will knock your SOCKS off."* So the service is a proxy that speaks a custom protocol.

A 404 page gives a hint: `Perhaps you're looking for /register-proxy ?`

A POST to `/register-proxy` expects a `host` and a `port`. The server connects back to that address, so the challenge is a callback: we must run a listener that the server can reach.

### Step 2 – Expose a listener

The machine has no public address, so an SSH reverse tunnel provides one:

```bash
ssh -R 0:localhost:9999 serveo.net
# Allocated port 26387 for remote forward
# serveousercontent.com:26387 now forwards to localhost:9999
```

Then register the tunnel:

```bash
curl -X POST -H "Content-Type: application/json" \
  -d '{"host":"serveousercontent.com","port":26387}' \
  https://proxy.cruxipher.crux-bphc.com/register-proxy
```

### Step 3 – Capture and understand the protocol

A raw TCP listener shows what the server sends. The exchange is:

```text
Server -> Client   [prefix: IP:port + newline]
Server -> Client   [4-byte len] greeting (459 bytes)
Server -> Client   [4-byte len] server RSA public key (PEM, 451 bytes)
Server -> Client   [4-byte len] server X25519 public key (32 bytes)
Server -> Client   [4-byte len] RSA-PSS signature of the X25519 key (256 bytes)

Client -> Server   [4-byte len] client certificate (PEM)
Client -> Server   [4-byte len] client X25519 public key (32 bytes)
Client -> Server   [4-byte len] RSA-PSS signature of the X25519 key (256 bytes)

Both sides: X25519 shared secret
            key = HKDF(shared_secret, info="handshake encryption") -> AES-256-GCM
Server -> Client   [4-byte len] AES-GCM message (nonce | ciphertext | tag)
```

The greeting spells out the protocol: the server sends its RSA key, then its X25519 key and signature. The client answers with a certificate from the CA, then its X25519 key and signature. Both sides derive an AES-GCM key from the shared secret. Every message is prefixed with a four-byte length.

### Step 4 – Certificate rejection

A self-signed client certificate, with the CA's name copied as the issuer, is rejected immediately with `{"success":false}`. The server verifies the certificate signature with the CA's public key, and a self-signed certificate does not carry that signature. We need a certificate signed by the CA's **private** key, and `ca_cert.pem` only contains the public certificate.

### Step 5 – Factor the CA key

The challenge hint says "I hope they make their service cheaper soon", which points to weak ("cheap") cryptography. The CA certificate's RSA modulus `n` was looked up on FactorDB, where its status is **FF (fully factored)**. The 2048-bit key was already factored, so the private key can be reconstructed from the public `p` and `q`.

### Step 6 – Rebuild the CA private key and forge a certificate

```python
# Derive the private exponent from p and q
phi = (p - 1) * (q - 1)
d = pow(e, -1, phi)

# CRT components
dmp1 = d % (p - 1)
dmq1 = d % (q - 1)
iqmp = pow(q, -1, p)

# Full RSA private key
ca_private_key = RSAPrivateNumbers(p, q, d, dmp1, dmq1, iqmp, ...).private_key()
```

With the CA key, we create a client certificate signed by the CA:

```python
client_cert = CertificateBuilder()
    .subject_name("proxy-node")
    .issuer_name(ca_cert.subject)          # "Pre-established CA"
    .public_key(client_rsa_key.public_key())
    .sign(ca_private_key, SHA256())
```

The certificate verifies against the CA's public key.

### Step 7 – Complete the handshake

Running the handshake with the CA-signed certificate:

| Step | Result |
|---|---|
| 1 | The server connects to the listener through the tunnel |
| 2 | The server sends the greeting, RSA key, X25519 key, and PSS signature |
| 3 | The client sends the CA-signed certificate, X25519 key, and PSS signature |
| 4 | The server verifies the certificate and accepts it |
| 5 | The X25519 exchange produces the shared secret |
| 6 | `HKDF(SHA256, salt=None, info=b'handshake encryption')` gives the AES-256-GCM key |
| 7 | The server sends a 137-byte encrypted message |
| 8 | AES-GCM decryption, with the nonce as the first 12 bytes |

Decrypted message:

> *"Hello Bob! No one can intercept us now MWAHAHAHA..... or can they?.... cruXipher{som4h4W_b4tt4r_th4n_eMud4ra}"*

### Techniques

| Technique | Details |
|---|---|
| Callback endpoint | `/register-proxy` makes the server connect to a host and port we supply |
| Reverse tunnel | `serveo.net` exposes a local listener on a public port |
| Protocol reverse engineering | Captured raw bytes and read the protocol out of the greeting |
| RSA factoring | The CA modulus was already fully factored on FactorDB |
| Certificate forgery | A client certificate signed with the recovered CA private key |
| Key exchange and encryption | X25519, HKDF-SHA256, AES-256-GCM |

> **Note:** The solver script used during the event was not kept, so the snippets above are the key operations rather than the complete program. The `p` and `q` values are on FactorDB under the modulus above.

### Flag

```
cruXipher{som4h4W_b4tt4r_th4n_eMud4ra}
```

---

## 6. mlg

**Category:** Binary exploitation.
**Service:** `nc 134.209.144.148 7834`
**Input:** `inputs/mlg/chall`

### Step 1 – Identify the binary

```bash
file inputs/mlg/chall
sha256sum inputs/mlg/chall
strings -a inputs/mlg/chall | rg 'gamertag|flag.txt|QUICKSCOPE|420'
```

The binary is a stripped, PIE, x86-64 ELF with **NX enabled**, **no stack canary**, and **Full RELRO**. Its strings include the menu, the `#420blazeit` banner, and `flag.txt`.

![Fingerprint and strings](images/M1_mlg_fingerprint.png)

*Figure 13: File type, hash, and the interesting strings.*

### Step 2 – Map the program

`main` (at `0x164b`) makes stdout and stderr unbuffered and then does three things:

1. Increments a global counter at `0x4058`.
2. Calls a gate function at `0x1567`, which prints `QUICKSCOPE???????` when the counter is greater than 1.
3. Enters a loop that prints the `#420blazeit` banner and the menu, then calls the menu function at `0x12a9`.

The menu reads an integer with `scanf("%d")`:

| Input | Handler |
|---|---|
| 1 | dorito (`0x14dd`) |
| 2 | doge (`0x1387`) |
| 3 | weed (`0x1498`) |
| 4 | noscope (`0x1522`) |
| 5 | exit |
| 420 | gamertag entry |

Entering `420` reads a gamertag with `read(0, buf, 0x80)`. The buffer `buf` is at `rbp-0x20`, so it holds 32 bytes, but the read accepts 128. Saved `rbp` sits at offset 32 and the return address at offset 40.

![Gamertag read](images/M2_mlg_gamertag_overflow.png)

*Figure 14: The `420` branch and the `read` into a 32-byte buffer.*

### Step 3 – Find the flag reader

The string `flag.txt` is referenced at `0x15b1`, inside a function that radare2's automatic analysis did not name. It starts at `0x158c`, right after the gate:

- If the counter at `0x4058` is greater than 1, it calls `fopen("flag.txt", "r")`, `fgets`, and `fputs` to stdout, then exits.
- Otherwise it prints `no mlg quickscope yet bruh ur ass deserves a segfault #getrekt` and raises `SIGABRT`.

![Flag reader](images/M3_mlg_flag_reader.png)

*Figure 15: The flag reader. It only prints the file when the counter is greater than 1.*

### Step 4 – Leak the PIE base

The doge handler prints a runtime address. When the first answer is not `yes`, the program asks "kil doge?". If the second answer is `yes`, it runs:

```c
printf("AAAAAAAAAAAAA%p\n", base + 0x1387);
```

The leaked value minus `0x1387` gives the PIE base.

Input sequence: `2` → `no` → `yes`.

### Step 5 – Plan the ROP chain

The counter starts at 1, so the flag reader will not print anything yet. Two overflows solve this:

| Stage | Return address | Effect |
|---|---|---|
| 1 | `base + 0x168f` | `main` increments the counter from 1 to 2 and calls the gate |
| 2 | `base + 0x1386` (`ret`), then `base + 0x158c` | The `ret` realigns the stack; the flag reader then prints the file |

The padding is 32 bytes followed by a fake saved `rbp`, so the first return address is at offset 40. The `ret` gadget keeps the stack aligned for `fopen` and `fgets`.

### Step 6 – Solve

Script: [`scripts/solve_mlg.py`](scripts/solve_mlg.py)

```bash
python3 scripts/solve_mlg.py remote 134.209.144.148 7834
```

The script was first tested against a local copy with a placeholder `flag.txt`, then run against the service:

![Solving against the service](images/M4_mlg_solve.png)

*Figure 16: The leak, the counter update, and the flag from the remote service.*

### Flag

```
cruXipher{mIg_n0_$C0p3_G3t_rek7_m8}
```
