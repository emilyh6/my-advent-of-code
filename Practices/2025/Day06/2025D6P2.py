#!/usr/bin/env python3
grid = []
total = 0

with open("2025D6.txt", "r") as file:
    grid = [list(line) for line in file]

width = len(grid[0])
height = len(grid) - 1

op_indices = []
for i in range(0, width):
    if grid[-1][i] in "+*":
        op_indices.append(i)

for j in range(0, len(op_indices)):
    curr_index = op_indices[j]
    operator = grid[-1][curr_index]
    end = 0
    if j + 1 < len(op_indices):
        end = op_indices[j+1] - 2
    else:
        end = width - 1

    running_total = None
    #print(f"{curr_index}, {end}")
    for k in range(end, curr_index - 1, -1):
        number = ""
        for row in range(0, height):
            digit = grid[row][k]
            #print(f"digit: {digit}")
            if digit != " ":
                number += digit
        number = number.strip()
        if not number:
            continue
       # print(f"number: {number}")
        if running_total is None:
            running_total = int(number)
        elif operator == "+":
            running_total += int(number)
        else:
            running_total *= int(number)

    total += running_total


print(total)