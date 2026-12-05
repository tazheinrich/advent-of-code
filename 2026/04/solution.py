from pathlib import Path

lines = Path(__file__).with_name("input.txt").read_text(encoding="utf-8").split()

def min_period(s):
    n = len(s)
    for p in range(1, n + 1):
        ok = True
        for start in range(p):
            known = {ch for ch in s[start::p] if ch != "?"}
            if len(known) > 1:
                ok = False
                break
        if ok:
            return p
    return n

total = sum(min_period(line) for line in lines)
print(f"Solution 1: {total}")

text = Path(__file__).with_name("input.txt").read_text(encoding="utf-8")
barcode = "".join(text.split())          # remove all newlines/whitespace

known = [(i, ch) for i, ch in enumerate(barcode) if ch != "?"]

def min_period(n, known):
    for p in range(1, n + 1):
        slots = {}
        ok = True
        for i, ch in known:
            j = i % p
            if slots.setdefault(j, ch) != ch:   # conflict in this slot
                ok = False
                break
        if ok:
            return p
    return n

print(f"Solution 2: {min_period(len(barcode), known)}")