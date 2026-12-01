# Part

input = """987654321111111
811111111111119
234234234234278
818181911112111"""

for l in input.splitlines():
    lst_l = list(l)
    max_val = max(set(lst_l))
    for i in range(0, len(l)):
        if lst_l[i] == max_val:
            max_idx = i

    print(f"Max val: {max_val}, Index: {max_idx}")
