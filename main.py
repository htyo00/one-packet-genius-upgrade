# One Packet, One Genius Upgrade: chili crisp sentence (171 chars, gate 180).
import os

ENTRY = "Stir in a spoonful of chili crisp and let its crunchy garlic, toasted chilies and fragrant oil bloom through the broth, turning a plain packet into a tingling, smoky bowl."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
