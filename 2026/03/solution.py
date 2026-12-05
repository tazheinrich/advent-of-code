from pathlib import Path

grid = Path(__file__).with_name("input.txt").read_text(encoding="utf-8").split()

trees = {(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"}

rows = len(grid)
cols = len(grid[0])

count = 0
for (r, c) in trees:
    for k in range(1, min(rows - r, cols - c)):
        if (r, c + k) in trees and (r + k, c) in trees and (r + k, c + k) in trees:
            count += 1

print(f"Solution 1: {count}")

from pathlib import Path

grid = Path(__file__).with_name("input.txt").read_text(encoding="utf-8").split()

trees = {(x, y) for y, row in enumerate(grid) for x, ch in enumerate(row) if ch == "#"}

n = max(len(grid), len(grid[0]))

count = 0
for (px, py) in trees:
    for a in range(1, n):
        for b in range(0, n):
            qx, qy = px + a, py + b          
            if (qx, qy) not in trees:
                continue
            sx, sy = px - b, py + a         
            if (sx, sy) not in trees:
                continue
            if (qx - b, qy + a) in trees:    
                count += 1

print(f"Solution 2: {count}")