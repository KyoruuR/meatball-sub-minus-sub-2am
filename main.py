import os

ENTRY = """Meatball Sub, Minus the Sub
You need exactly three things: 4 cooked frozen meatballs, 1/3 cup marinara, and a loose handful of shredded mozzarella.
Drop the meatballs and marinara into a big mug. Microwave 2 minutes, stir, then 60-90 seconds more until bubbling at the edges. Blanket with mozzarella and nuke 30 seconds, just until it melts into strings. Fork it straight from the mug: saucy, cheesy, midnight comfort, one dish to rinse.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
