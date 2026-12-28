# cruXipher CTF – Misc Writeups

| Challenge | Category | Flag |
|---|---|---|
| Minecraft Seed | Misc / OSINT | `cruXipher{123321}` |
| buncharandoms | Misc / Forensics | `cruXipher{1_l0v3_3x1f_m3t4dat4}` |

---

## 1. Minecraft Seed

### Description

> Your friend finds a video uploaded on youtube with a minecraft world and wants to know the seed. All he knows is that it's between 100k and 150k. Make sure to submit the flag in the format of `cruXipher{seed}`

We are given `images.zip` containing 5 screenshots from the video.

### Step 1 – Read the debug screens

All five screenshots have the F3 debug screen open, which leaks a lot:

- Version: **Minecraft 1.21.3 (vanilla)**, Java Edition
- `XYZ` / `Block` – player coordinates
- `Chunk` – chunk the player is in
- `Targeted Block` – block the crosshair is on

![Desert pyramid with F3 open](images/image4_pyramid.png)

Each screenshot shows a different structure:

| Screenshot | Structure | Chunk | Notes |
|---|---|---|---|
| image4.png | Desert pyramid | -120, 5 | Targeted block `-1914, 70, 85` (sandstone) |
| image5.png | Jungle temple | -274, 1 | Targeted block `-4367, 72, 36` (mossy cobblestone) |
| image2.png | Woodland mansion (on the roof) | 182, -293 | Player at `2922, 110, -4677` |
| image3.png | Stronghold (end portal) | -123, 2 | Not used – depends on biomes |
| image.png | Dark forest | -31, -4 | Not used |

![Jungle temple](images/challenge_image5.png)
![Woodland mansion roof](images/challenge_image2.png)

### Step 2 – Why we can brute force

In Java Edition, desert pyramids, jungle temples and woodland mansions are placed by `RandomSpreadStructurePlacement`. Their chunk position depends **only** on the world seed, the region and a fixed salt per structure – no terrain or biome generation is needed. So we can check every seed from 100000 to 150000 in a few seconds.

How the game picks the start chunk:

1. The world is split into regions of `spacing × spacing` chunks.
2. For a region `(rX, rZ)`, `java.util.Random` is seeded with
   `rX * 341873128712 + rZ * 132897987541 + worldSeed + salt`
3. Offset in the region = `nextInt(spacing - separation)` for X and Z
   (mansions use a triangular spread: average of two `nextInt` calls).

| Structure | spacing | separation | salt |
|---|---|---|---|
| Desert pyramid | 32 | 8 | 14357617 |
| Jungle temple | 32 | 8 | 14357619 |
| Woodland mansion | 80 | 20 | 10387319 (triangular) |

### Step 3 – Brute force

Script: [`seed_bruteforce.py`](scripts/seed_bruteforce.py)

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

**Pass 1** – keep seeds where the pyramid and the jungle temple both land within 1 chunk of what we saw. The tolerance is there because the player can be standing in the chunk next to the structure's start chunk. This leaves **19 candidates**.

**Pass 2** – narrow it down:

- The pyramid is 21×21 blocks and is built from the corner of its start chunk. The targeted block `(-1914, 85)` only fits if the start chunk is exactly **(-120, 5)**.
- The mansion is huge, so the player on its roof can be a few chunks away from its start chunk – allow up to 4 chunks.

Only one seed passes both:

![Brute force output](images/seed_bruteforce_output.png)

Seed **123321** → pyramid `(-120, 5)`, temple `(-273, 2)`, mansion `(182, -289)` (4 chunks from the player on the roof).

### Flag

```
cruXipher{123321}
```

---

## 2. buncharandoms

### Description

> No cats were harmed during the naming of these files

We are given `buncharandoms.zip`.

### Step 1 – Look at the files

Unzipping gives a folder `output_pixels/` with **841** JPEGs with random names.

```bash
ls output_pixels | wc -l     # 841
file output_pixels/*.jpg
```

![file output](images/file_output.png)

Every file is a **10×10** JPEG with an **Exif** block (`direntries=1`).
841 = **29 × 29**, which is exactly the size of a version 3 QR code. So each file is one module/tile of a 29×29 grid. The hint says the file names ("no cats were harmed during the naming") are random, so the order must be hidden somewhere else.

### Step 2 – Check the EXIF metadata

```bash
exiftool CQJCFPKWQaUSrL.jpg
```

![exiftool output](images/exiftool.png)

The only interesting tag is **User Comment**, which mixes a word with digits:

| UserComment | Digits only → index |
|---|---|
| `789elfin` | 789 |
| `34rot9ten` | 349 |
| `4enter66` | 466 |
| `ra1mpan5t1` | 151 |

Stripping the letters gives a number for every tile, and the numbers go from **1 to 841** with no repeats – the tile's position in the grid.

### Step 3 – Rebuild the image

Script: [`assemble_qr.py`](scripts/assemble_qr.py)

```python
for f in glob.glob("output_pixels/*.jpg"):
    comment = Image.open(f).getexif().get_ifd(0x8769)[0x9286][8:].decode()  # UserComment
    k = int(re.sub(r"\D", "", comment)) - 1          # 1-based index
    img.paste(Image.open(f), ((k % 29) * 10, (k // 29) * 10))
```

Each tile goes to column `(index-1) % 29`, row `(index-1) // 29`. The result is a QR code:

![Reassembled QR](images/reassembled_qr.png)

### Step 4 – Decode

Scanning the QR gives a Base64 string:

```
Y3J1WGlwaGVyezFfbDB2M18zeDFmX20zdDRkYXQ0fQ==
```

![QR scan result](images/qr_scan.png)

```bash
echo Y3J1WGlwaGVyezFfbDB2M18zeDFmX20zdDRkYXQ0fQ== | base64 -d
cruXipher{1_l0v3_3x1f_m3t4dat4}
```

### Flag

```
cruXipher{1_l0v3_3x1f_m3t4dat4}
```
