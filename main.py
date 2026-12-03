import os

EMOJI = "\U0001FAE0"  # MELTING FACE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(EMOJI)
