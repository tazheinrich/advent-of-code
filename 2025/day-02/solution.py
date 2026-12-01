# Part 1
counter = 0

with open("input.txt") as f:
    for line in f:
        new_line = line.split(",")

        for nl in new_line:
            lower_bound, upper_bound = nl.split("-")

            if int(lower_bound) > int(upper_bound):
                continue

            for v in range(int(lower_bound), int(upper_bound) + 1):
                str_v = str(v)
                len_v = len(str_v)
                if len_v % 2 == 0:
                    div_pos = int(len_v / 2)
                    lv, lr = str_v[:div_pos], str_v[div_pos:]
                    if lv == lr:
                        counter += v

print(f"Solution Part 1: {counter}")

counter = 0

test_input = """11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
1698522-1698528,446443-446449,38593856-38593862,565653-565659,
824824821-824824827,2121212118-2121212124"""

new_line = test_input.replace("\n", "").split(",")

with open("input.txt") as f:
    for line in f:
        new_line = line.split(",")

        for nl in new_line:
            lower_bound, upper_bound = nl.split("-")
            if int(lower_bound) > int(upper_bound):
                continue

            for v in range(int(lower_bound), int(upper_bound) + 1):
                str_v = str(v)
                len_v = len(str_v)

                if len(set(str_v)) == 1:
                    counter += v
                    continue
                
                for i in range(1, len_v // 2 + 1):
                    if len_v % i == 0:
                        parts = list(str_v[:i])
                        repetitions = len_v // i
                        if parts * repetitions == list(str_v):
                            counter += v
                            break


print(f"Solution Part 2: {counter}")
