import re

input_file = "emo.doc"      # Change to your filename
output_file = "output.txt"

with open(input_file, "r", encoding="utf-8", errors="ignore") as f:
    data = f.read()

# Extract everything after '][(s)]w' until the next occurrence
matches = re.findall(r'\]\[\(s\)\]w(.*?)(?=\]\[\(s\)\]w|$)', data)

with open(output_file, "w", encoding="utf-8") as f:
    for item in matches:
        f.write(item.strip() + "\n")

print(f"Extracted {len(matches)} items.")
print(f"Saved to {output_file}")
