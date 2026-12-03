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
        for dx in range(1, width - x):
            for dy in range(0, height):
                if y + dy >= height:
                    break
                if grid[y + dy][x + dx] != tree:
                    continue
                bottom_left = (y + dx, x - dy)
                bottom_right = (y + dx + dy, x + (dx - dy))
                if bottom_left[0] < 0 \
                    or bottom_left[0] >= height \
                    or bottom_left[1] < 0 \
                    or bottom_left[1] >= width \
                    or bottom_right[0] < 0 \
                    or bottom_right[0] >= height \
                    or bottom_right[1] < 0 \
                    or bottom_right[1] >= width:
                    continue
                total += (1 if grid[bottom_left[0]][bottom_left[1]] == tree and grid[bottom_right[0]][bottom_right[1]] == tree else 0)

print(total)