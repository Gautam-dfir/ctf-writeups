from PIL import Image, ImageOps, ImageEnhance
import os

INPUT = "challenge.png"
OUTPUT = "box_15_01"

img = Image.open(INPUT).convert("RGB")

cols = 40
rows = 25

W, H = img.size

# Row 15, Column 1
col = 0
row = 14

# Slightly expand crop around the calculated cell
# so QR border/modules don't get cut off
pad_x = max(2, int(W / cols * 0.08))
pad_y = max(2, int(H / rows * 0.08))

left   = round(col * W / cols) - pad_x
top    = round(row * H / rows) - pad_y
right  = round((col + 1) * W / cols) + pad_x
bottom = round((row + 1) * H / rows) + pad_y

# Keep coordinates inside image
left = max(0, left)
top = max(0, top)
right = min(W, right)
bottom = min(H, bottom)

qr = img.crop((left, top, right, bottom))

# Convert grayscale
qr = ImageOps.grayscale(qr)

# Upscale
scale = 8
qr = qr.resize(
    (qr.width * scale, qr.height * scale),
    Image.Resampling.NEAREST
)

# Increase contrast
qr = ImageEnhance.Contrast(qr).enhance(3.0)

# Save main version
qr.save(f"{OUTPUT}_upscaled.png")

# Create inverted version
inv = ImageOps.invert(qr)
inv.save(f"{OUTPUT}_inverted.png")

# Create threshold versions
for threshold in [80, 100, 120, 140, 160, 180, 200]:
    bw = qr.point(
        lambda p, t=threshold: 255 if p > t else 0
    )
    bw.save(f"{OUTPUT}_threshold_{threshold}.png")

print("[+] Created:")
print("    box_15_01_upscaled.png")
print("    box_15_01_inverted.png")
print("    box_15_01_threshold_*.png")
