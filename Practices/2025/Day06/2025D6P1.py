#!/usr/bin/env python3
grid = []
total = 0

with open("2025D6.txt", "r") as file:
    grid = [line.strip().split() for line in file]

equations = len(grid[0])
equation_size = len(grid) - 1

for i in range(0, equations):
    is_add = grid[-1][i] == "+"
    running_total = int(grid[0][i])
    for j in range(1, equation_size):
        if is_add:
            running_total += int(grid[j][i])
        else:
            running_total *= int(grid[j][i])
    total += running_total

print(total)