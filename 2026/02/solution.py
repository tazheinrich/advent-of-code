from pathlib import Path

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