#!/usr/bin/env python3
grid = []
tree = "#"
total = 0

with open("2026D3.txt", "r") as file:
    grid = [line.strip() for line in file]

width = len(grid[0])
height = len(grid)

for y in range(height):
    for x in range(width):
        if grid[y][x] != tree:
            continue
        for spot in range(1, width - x):
            if y + spot >= height or x + spot >= width:
                continue
            if grid[y][x + spot] != tree:
                continue
            total += (1 if grid[y + spot][x] == tree and grid[y + spot][x + spot] == tree else 0)

print(total)