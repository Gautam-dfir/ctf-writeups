from PIL import Image

img = Image.open("challenge.png")

cols = 40
rows = 25

w, h = img.size

left   = round(0 * w / cols)
top    = round(14 * h / rows)
right  = round(1 * w / cols)
bottom = round(15 * h / rows)

crop = img.crop((left, top, right, bottom))
crop.save("box_15_01.png")

print("Saved: box_15_01.png")
