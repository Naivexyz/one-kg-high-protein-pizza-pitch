# Pitch the 1 kg High-Protein Pizza — make.fun entry.
# One original pitch, written in this session. The program writes it to
# <output>/entry.txt (MAKEFUN_OUTPUT_DIR overrides /output for local
# checks) and prints it to stdout.
# Deterministic: no input, no network, no randomness, no clock.

import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Protein arithmetic for the full 1 kg pizza (150 g protein total):
# 250 g high-protein flour ~31 g + 200 g Greek yoghurt ~20 g
# + 120 g tomato sauce ~2 g + 120 g mozzarella ~24 g
# + 200 g chicken breast ~62 g + 30 g parmesan ~11 g
# + 80 g peppers and mushrooms ~0 g = 1,000 g, ~150 g protein.
PITCH = (
    "A whole kilo of pizza, built like a gym meal, eaten like a cheat meal. "
    "Knead 250 g high-protein flour with 200 g Greek yoghurt into a crust that bakes "
    "crisp at the edges. Spread 120 g tomato sauce, scatter 120 g mozzarella and "
    "30 g parmesan, then load 200 g sliced chicken breast with 80 g peppers and "
    "mushrooms. 150 g of protein in one kilo: flour 31, yoghurt 20, mozzarella 24, "
    "chicken 62, the rest parmesan and sauce. Twenty minutes in a hot home oven: "
    "bubbling, golden, sliced four ways. Bake it tonight — pizza night, with "
    "150 g of protein."
)

os.makedirs(OUT_DIR, exist_ok=True)
assert 1 <= len(PITCH) <= 600 and PITCH.strip(), "entry must be 1-600 chars"
with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(PITCH)
print(PITCH)
print(f"[{len(PITCH)} chars]")
