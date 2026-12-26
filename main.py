import os
line = "Mayo the outside of thick sourdough, sandwich sharp cheddar and Gruyere with a pinch of mustard powder, cook low in a dry skillet 4 minutes a side, press gently, rest 1 minute for a crisp crust."
assert len(line) <= 200, len(line)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
