from pathlib import Path
from collections import Counter

colors = "roygbv"
program = Path(__file__).with_name("input.txt").read_text(encoding="utf-8").strip()

pos = 0
total = 0

for c in program:
    t = colors.index(c)
    d = (t - pos) % 6
    if d == 0:
        d = 6
    total += d
    pos = t

print(f"Solution 1: {total}")

counts = Counter(program)
pos = 0
total = 0

for _ in range(len(program)):
    best_d, best_t = 0, None
    for t, c in enumerate(colors):
        if counts[c] == 0:
            continue
        d = (t - pos) % 6 or 6
        if d > best_d:
            best_d, best_t = d, t
    counts[colors[best_t]] -= 1
    total += best_d
    pos = best_t

print(f"Solution 2: {total}")