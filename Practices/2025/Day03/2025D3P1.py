#!/usr/bin/env python3
total = 0

with open("2025D3.txt", "r") as file:
    for line in file:
        line = line.strip()

        if not line:
            continue

        current_tens = 0
        tens_index = 0
        for i in range(0, len(line) - 1):
            curr = int(line[i])
            if curr > current_tens:
                current_tens = curr
                tens_index = i

        current_ones = 0
        for j in range (tens_index + 1, len(line)):
            curr = int(line[j])
            if curr > current_ones:
                current_ones = curr

        joltage = (current_tens * 10) + current_ones
        print(joltage)
        total += joltage

    print(total)