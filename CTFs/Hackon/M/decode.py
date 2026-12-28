
from PIL import Image
import numpy as np
import csv
import sys

img = np.array(Image.open(sys.argv[1]).convert("RGB"))

h, w, _ = img.shape

# Sample middle portion of image vertically.
# Median reduces noise and compression artifacts.
colors = np.median(
    img[h//3:2*h//3, :, :],
    axis=0
).astype(int)

# Detect horizontal transitions between colored stripes
threshold = 12

diff = np.max(
    np.abs(np.diff(colors, axis=0)),
    axis=1
)

boundaries = np.where(diff > threshold)[0] + 1
edges = np.concatenate(([0], boundaries, [w]))

rgb_list = []

for x1, x2 in zip(edges[:-1], edges[1:]):
    rgb = np.median(colors[x1:x2], axis=0)
    rgb = tuple(int(v) for v in rgb)
    rgb_list.append((x1, x2, *rgb))

with open("rgb.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["start_x", "end_x", "R", "G", "B"])
    writer.writerows(rgb_list)

data = bytes(
    value
    for row in rgb_list
    for value in row[2:]
)

open("decoded.bin", "wb").write(data)

print("Total stripes:", len(rgb_list))
print("RGB values:")
for row in rgb_list:
    print(row)

print("\nHEX:")
print(data.hex())

print("\nASCII (replacement for invalid bytes):")
print(data.decode("ascii", errors="replace"))

print("\nUTF-8:")
print(data.decode("utf-8", errors="replace"))

# Individual color channels
for i, name in enumerate("RGB"):
    channel = bytes(row[2+i] for row in rgb_list)
    print(name, ":", channel.decode("latin-1"))

