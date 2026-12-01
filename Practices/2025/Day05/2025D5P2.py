#!/usr/bin/env python3
ranges = []
fresh = 0

with open("2025D5.txt", "r") as file:
    for line in file:
        line = line.strip()

        if not line:
            continue

        if "-" not in line:
            continue

        start, end = line.split("-")
        start = int(start)
        end = int(end)

        ranges.append((start, end))

ranges.sort()
merged = [ranges[0]]

for curr in ranges[1:]:
    prev = merged[-1]
    starts_inside = prev[0] <= curr[0] <= prev[1]
    ends_inside = prev[0] <= curr[1] <= prev[1]
    if starts_inside and ends_inside:
        continue
    elif starts_inside and not ends_inside:
        curr = (prev[0], curr[1])
        merged[-1] = curr
    elif ends_inside and not starts_inside:
        curr = (curr[0], prev[1])
        merged[-1] = curr
    elif curr[0] > prev[1] or curr[1] < prev[0]:
        merged.append(curr)

for t in merged:
    fresh += t[1] - t[0] + 1

print(fresh)