#!/usr/bin/env python3
start = 0
end = 0
total = 0

with open("2025D2.txt", "r") as file:
    for line in file:
        line = line.strip()

        if not line:
            continue

        start, end = line.split("-")
        if len(start) % 2 > 0 and len(end) % 2 > 0:
            continue
        
        for i in range(int(start), int(end)):
            digits = str(i)
            if len(digits) % 2 > 0:
                continue

            half = int(len(digits)/2)
            if digits[0:half] == digits[half:]:
                total += i

    print(total)