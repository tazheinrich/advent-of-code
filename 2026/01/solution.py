from pathlib import Path 
from collections import Counter
from math import prod

# input_data = """57
# 57
# 55
# 57
# 76
# 78
# 57
# 45
# 43
# 78
# 43
# 76
# 43
# 78
# 57
# 45
# 57
# 76
# 43
# 43
# 76
# """

input_data = Path(__file__).with_name("input.txt").read_text(encoding="utf-8")

lines = input_data.splitlines()

counts = Counter(lines)

top_three = [value for value, _ in counts.most_common(3)]
bottom_three = [value for value, _ in counts.most_common()[-3:]]

solution1 = prod(map(int, top_three))
solution2 = prod(map(int, bottom_three))

print(f"Solution 1: {solution1}")
print(f"Solution 2: {solution2}")
