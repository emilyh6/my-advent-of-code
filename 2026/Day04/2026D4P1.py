#!/usr/bin/env python3
total = 0

with open("2026D4.txt", "r") as file:
    for line in file:
        line = line.strip()
        length = len(line)

        pattern = line[0]
        index = 0
        end_of_line = False
        while not end_of_line:
            for j in range(length):
                char = line[j]
                if pattern[index] != char and pattern[index] != "?" and char != "?":
                    pattern_length = len(pattern) + 1
                    pattern = "?" * pattern_length
                    index = 0
                    break
                elif pattern[index] == "?":
                    pattern = pattern[:index] + char + pattern[index+1:]

                index = (index + 1) % len(pattern)
            else:
                #print(f"{line} has a pattern of {pattern}")
                total += len(pattern)
                end_of_line = True


print(total)