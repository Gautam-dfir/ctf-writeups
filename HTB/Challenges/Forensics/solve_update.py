import re

input_file = "emo.doc"      # Apni file ka naam

# Binary mode mein file padho
with open(input_file, "rb") as f:
    data = f.read()

# Bytes ko text mein convert karo
text = data.decode("latin1", errors="ignore")

# Pattern ke baad ka data extract karo
matches = re.findall(r'\]\[\(s\)\]w(.*?)(?=\]\[\(s\)\]w|$)', text)

# Save
with open("output.txt", "w", encoding="utf-8") as f:
    for m in matches:
        f.write(m + "\n")

print(f"Found {len(matches)} matches.")
