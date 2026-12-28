from PIL import Image
import os

input_file = "challenge.png"
output_dir = "boxes"

cols = 40
rows = 25

os.makedirs(output_dir, exist_ok=True)

img = Image.open(input_file)

width, height = img.size

box_w = width / cols
box_h = height / rows

count = 0

for row in range(rows):
    for col in range(cols):

        left = round(col * box_w)
        top = round(row * box_h)
        right = round((col + 1) * box_w)
        bottom = round((row + 1) * box_h)

        crop = img.crop((left, top, right, bottom))

        filename = f"box_{row+1:02d}_{col+1:02d}.png"
        crop.save(os.path.join(output_dir, filename))

        count += 1

print(f"Done! {count} boxes created.")
