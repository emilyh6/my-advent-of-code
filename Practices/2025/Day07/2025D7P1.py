#!/usr/bin/env python3
grid = []
total = 0

with open("2025D7.txt", "r") as file:
    grid = [line.strip() for line in file]

beams = {grid[0].index("S")}

for i in range(1, len(grid)):
    next_beams = set()
    for b in beams:
        if grid[i][b] == "^":
            total += 1
            next_beams.add(b+1)
            next_beams.add(b-1)
        else:
            next_beams.add(b)
    beams = next_beams

    

print(total)