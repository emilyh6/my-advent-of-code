#!/usr/bin/env python3
grid = []
total = 0

with open("2025D7.txt", "r") as file:
    grid = [line.strip() for line in file]

beams = {grid[0].index("S"): 1}

for i in range(1, len(grid)):
    split = {}
    for b in beams.keys():
        if grid[i][b] == "^":
            split[b+1] = split.get(b+1, 0) + beams[b]
            split[b-1] = split.get(b-1, 0) + beams[b]
        else:
            split[b] = split.get(b, 0) + beams[b]
    beams = split


for i in beams.values():
    total += i

print(total)