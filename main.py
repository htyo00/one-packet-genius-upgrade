# Midnight Satay Broth: peanut butter sentence (148 chars, gate 180).
# QC: entry length verified 148 chars, within 1-180 gate; writes /output/entry.txt (no trailing newline).
import os

ENTRY = "Whisk a heaped spoon of peanut butter into the hot, starchy broth until it melts silky and nutty, clinging to every strand like a quick satay sauce."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
