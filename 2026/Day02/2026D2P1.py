#!/usr/bin/env python3
distance = 0
instructions = []
pattern = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}
loop = 6

with open("2026D2.txt", "r") as file:
    for line in file:
        line = line.strip()
        instructions = list(line)

curr_pos = pattern["r"]
for instr in instructions:
    if instr not in "roygbv":
        continue
    next_pos = pattern[instr]
    if next_pos < curr_pos:
        distance += loop - curr_pos + next_pos
    elif next_pos == curr_pos:
        distance += loop
    else:
        distance += next_pos - curr_pos
    curr_pos = next_pos

print(distance)