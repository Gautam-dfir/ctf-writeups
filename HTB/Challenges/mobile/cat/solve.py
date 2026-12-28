import zlib

# Read the Android backup file
data = open('cat.ab', 'rb').read()

# Find the zlib magic header (0x78) and attempt decompression
for off in range(len(data) - 1):
    if data[off] == 0x78:
        try:
            candidate = data[off:]
            out = zlib.decompress(candidate)
            open('cat.tar', 'wb').write(out)
            print(f'zlib stream found and decompressed at byte offset: {off}')
            break
        except Exception:
            pass
