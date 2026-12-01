#!/usr/bin/env python3
grid = []

with open("2025D4.txt", "r") as file:
    grid = [line.strip() for line in file]

height = len(grid)
width = len(grid[0])

total = 0

for y in range(0, height):
    for x in range (0, width):
        if grid[y][x] != "@":
            continue
        
        neighbours = 0

        for dy in range(-1,2):
            for dx in range(-1,2):
                if dy == 0 and dx == 0:
                    continue

                iy = y + dy
                ix = x + dx
                
                if 0 <= iy < height and 0 <= ix < width:
                    #print("[" + ix + ", " + iy + "] = " + grid[iy][ix])
                    neighbours += (1 if grid[iy][ix] == "@" else 0)

        if neighbours < 4:
            total += 1

print(total)