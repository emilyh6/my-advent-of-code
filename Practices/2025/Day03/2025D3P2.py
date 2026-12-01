#!/usr/bin/env python3
digits = 12
total = 0

with open("2025D3.txt", "r") as file:
    for line in file:
        line = line.strip()

        if not line:
            continue

        current_index = -1
        joltage = 0
        for i in range(digits, 0, -1):
            current_digit = 0
            for j in range(current_index + 1, len(line) - (i - 1)):
                curr = int(line[j])
                if curr > current_digit:
                    current_digit = curr
                    current_index = j
            joltage += current_digit * pow(10,i - 1)
        
        print(joltage)
        total += joltage

    print(total)