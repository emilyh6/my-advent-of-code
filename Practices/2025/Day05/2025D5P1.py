#!/usr/bin/env python3
ranges = []
ids = []
fresh = 0

with open("2025D5.txt", "r") as file:
    for line in file:
        line = line.strip()

        if not line:
            continue

        if "-" in line:
            start, end = line.split("-")
            ranges.append((int(start), int(end)))
        else:
            ids.append(int(line))

for i in ids:
    for range in ranges:
        if range[0] <= i <= range[1]:
            fresh += 1
            break

print(fresh)