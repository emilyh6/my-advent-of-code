#!/usr/bin/env python3

seed = ""
step = 1
start_pos = 0
length = 0
total_length = 0

with open("2026D8.txt", "r") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue

        if line.startswith("Seed: "):
            seed = line.replace("Seed: ", "")
        elif line.startswith("Password start: "):
            start_pos = int(line.replace("Password start: ", ""))
        elif line.startswith("Password length: "):
            length = int(line.replace("Password length: ", ""))

total_length = start_pos + length

while len(seed) < total_length:
    start = step - 1
    end = (step * 2) - 1
    subseed = seed[start:end]
    subseed = subseed[::-1]
    seed += subseed
    step += 1

#print(seed)
print(seed[start_pos - 1: total_length - 1])

