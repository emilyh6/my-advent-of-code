#!/usr/bin/env python3

seed = ""
start_pos = 0
length = 0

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

length_of_seed = len(seed)

def char_at(pos):
    while pos >= length_of_seed:
        lo, hi = 1, 2
        while length_of_seed + hi * (hi + 1) // 2 <= pos:
            hi *= 2
        while lo < hi:
            mid = (lo + hi) // 2
            if length_of_seed + mid * (mid + 1) // 2 > pos:
                hi = mid
            else:
                lo = mid + 1
        step = lo
        k = pos - (length_of_seed + (step - 1) * step // 2)
        pos = 2 * step - 2 - k
    return seed[pos]

def password(start, length):
    return "".join(char_at(start - 1 + i) for i in range(length))

print(password(100000000000000 + start_pos, length)) 