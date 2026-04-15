import random

with open("data/dataset.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

expanded = []

for _ in range(1500):
    line = random.choice(lines)
    expanded.append(line.strip())

with open("data/dataset.txt", "w", encoding="utf-8") as f:
    for line in expanded:
        f.write(line + "\n")

print("✅ Expanded dataset to 1500+ lines!")