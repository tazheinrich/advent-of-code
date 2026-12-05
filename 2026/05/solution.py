from pathlib import Path
import re

text = Path(__file__).with_name("input.txt").read_text(encoding="utf-8")
buttons = re.findall(r"\[([^\]]+)\]", text)

def press(v, b):
    s = str(v)
    if b == "oct":
        return int(oct(v)[2:])
    if b == "bksp":
        return int(s[:-1] or "0")
    if b.startswith("*"):
        return v * int(b[1:])
    if b.startswith("/"):
        return v // int(b[1:])
    if "->" in b:
        a, c = b.split("->")
        return int(s.replace(a, c))
    # plain number: append
    return int(b) if v == 0 else int(s + b)

reached = {0}
frontier = {0}
for _ in range(3):
    frontier = {press(v, b) for v in frontier for b in buttons}
    reached |= frontier

print(f"Solution 1: {sum(reached)}")

LIMIT = 9999

reached = {0}
stack = [0]
while stack:
    v = stack.pop()
    for b in buttons:
        w = press(v, b)
        if w > LIMIT:
            continue          
        if w not in reached:
            reached.add(w)
            stack.append(w)

print(f"Solution 2: {sum(reached)}")