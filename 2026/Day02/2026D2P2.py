#!/usr/bin/env python3
distance = 0
instructions = {}
pattern = ["r", "v", "b", "g", "y", "o"]

with open("2026D2.txt", "r") as file:
    for line in file:
        line = list(line.strip())

        for letter in line:
            if letter in instructions.keys():
                instructions[letter] += 1
            else:
                instructions[letter] = 1

curr_index = 0
pot_distance = 6
while any(value > 0 for value in instructions.values()):
    curr_pos = pattern[curr_index]
    if curr_pos not in instructions.keys() or instructions[curr_pos] <= 0:
        curr_index += 1
        pot_distance -= 1
    else:
        distance += pot_distance
        instructions[curr_pos] -= 1
        pot_distance = 6


print(distance)