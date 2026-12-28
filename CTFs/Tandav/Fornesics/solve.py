from hashlib import sha256
from io import BytesIO
from zipfile import ZipFile

from PIL import Image

with ZipFile("09-fifty-frames.zip") as archive:
    with Image.open(BytesIO(archive.read("album/DCIM_1037.png"))) as image:
        timestamp = image.info["DateTime"]
        red = image.convert("RGB").tobytes()[::3]

bits = "".join(str(value & 1) for value in red)
length = int(bits[:32], 2)
payload = bits[32:32 + length * 8]
ciphertext = bytes(int(payload[i:i + 8], 2) for i in range(0, len(payload), 8))

seed = sha256(timestamp.encode()).digest()
keystream = sha256(seed + bytes(4)).digest()
print(bytes(c ^ k for c, k in zip(ciphertext, keystream)).decode())
