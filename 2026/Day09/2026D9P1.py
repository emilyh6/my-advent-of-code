#!/usr/bin/env python3

traces = {
    "#": (False, False, False, False),
    "|": (True, True, False, False),
    "-": (False, False, True, True),
    "F": (False, True, True, False),
    "7": (False, True, False, True),
    "L": (True, False, True, False),
    "J": (True, False, False, True)
}

shapes = {k: v for k, v in traces.items() if k != "#"}

N, S, E, W = 0, 1, 2, 3
OFFSETS = {N: (-1, 0), S: (1, 0), E: (0, 1), W: (0, -1)}

costs = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

grid = []

def neighbor_state(y, x, d):
    dy, dx = OFFSETS[d]
    ny, nx = y + dy, x + dx
    if not (0 <= ny < length and 0 <= nx < width):
        return False
    char = grid[ny][nx]
    if char == ".":
        return None 
    return traces[char][d ^ 1]

def find_candidates(y, x):
    states = [neighbor_state(y, x, d) for d in (N, S, E, W)]
    result = []
    for name, conns in shapes.items():
        if all(s is None or s == c for s, c in zip(states, conns)):
            result.append(name)
    return result

with open("2026D9.txt", "r") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue

        grid.append(list(line))

length = len(grid)
width = len(grid[0])

changed = True
while changed:
    changed = False
    for y in range(length):
        for x in range(width):
            if grid[y][x] != ".":
                continue
            candidates = find_candidates(y,x)
            if len(candidates) == 1:
                grid[y][x] = candidates[0]
                changed = True

total = 0
for y in range(length):
    for x in range(width):
        if grid[y][x] == "." or grid[y][x] == "#":
            continue
        base_cost = costs[grid[y][x]]
        multiplier = 1 + y + (1000 * x)
        total += (base_cost * multiplier)

print(total)