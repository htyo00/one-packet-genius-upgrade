# Lime and Peanut Crunch: lime and crushed roasted peanuts sentence (147 chars, gate 180).
# QC: entry length verified 147 chars, within 1-180 gate; writes /output/entry.txt (no trailing newline).
import os

ENTRY = "Squeeze half a lime over the steaming bowl and shower it with crushed roasted peanuts, so every salty, springy bite snaps bright, sour and crunchy."

assert len(ENTRY) == 147

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
