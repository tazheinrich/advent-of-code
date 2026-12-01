# Part 1
dial_size: int = 100
curr_pos: int = 50
counter: int = 0

with open("input.txt") as f:
    for line in f:
        direction = line[0]
        steps = int(line[1:])

        if direction == "L":
            steps = -steps

        curr_pos = (curr_pos + steps) % dial_size
        counter += curr_pos == 0

print(f"Solution Part 1: {counter}")

# Part 2
dial_size = 100
curr_pos = 50
counter = 0


with open("input.txt") as f:
    for line in f:
        direction = line[0]
        steps = int(line[1:])

        if direction == "R":
            counter += (curr_pos + steps) // dial_size
            curr_pos = (curr_pos + steps) % dial_size

        elif direction == "L":
            if curr_pos == 0:
                counter += steps // dial_size
            else:
                counter += (steps + dial_size - curr_pos) // dial_size

            curr_pos = (curr_pos - steps) % dial_size


print(f"Solution Part 2: {counter}")
