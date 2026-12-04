"""Write a single emoji (the wallet-mood entry) to /output/entry.txt."""

import os

EMOJI = "\U0001FAE0"  # MELTING FACE
OUTPUT_PATH = "/output/entry.txt"

os.makedirs("/output", exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
    f.write(EMOJI)
