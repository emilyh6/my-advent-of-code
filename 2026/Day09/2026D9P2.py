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

def find_contradiction():
    changed = True
    while changed:
        changed = False
        for y in range(length):
            for x in range(width):
                if grid[y][x] != ".":
                    continue
                candidates = find_candidates(y,x)
                if len(candidates) == 0:
                    return False 
                if len(candidates) == 1:
                    grid[y][x] = candidates[0]
                    changed = True
    return True

def detect_early_loop():
    visited = set()
    for sy in range(length):
        for sx in range(width):
            if grid[sy][sx] in (".", "#") or (sy,sx) in visited:
                continue
            y, x = sy, sx
            d = traces[grid[y][x]].index(True)
            count = 0
            while True:
                visited.add((y,x))
                count += 1
                dy, dx = OFFSETS[d]
                y, x = y + dy, x + dx
                if (y,x) == (sy,sx):
                    if count != open_cells:
                        return False
                    break
                char = grid[y][x]
                if char == "." or (y,x) in visited:
                    break
                entered = d ^ 1
                d = next(i for i in range(4) if traces[char][i] and i != entered)
    return True

def solve():
    if not find_contradiction() or not detect_early_loop():
        return False

    best = None
    for y in range(length):
        for x in range(width):
            if grid[y][x] == ".":
                candidates = find_candidates(y,x)
                if best is None or len(candidates) < len(best[2]):
                    best = (y,x,candidates)
    if best is None:
        return True

    y, x, cands = best
    saved = [row[:] for row in grid]
    for shape in cands:
        grid[y][x] = shape
        if solve():
            return True
        grid[:] = [row[:] for row in saved]
    return False

with open("2026D9.txt", "r") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue

        grid.append(list(line))

length = len(grid)
width = len(grid[0])
open_cells = sum(1 for row in grid for ch in row if ch != "#")

solve()
    

total = 0
for y in range(length):
    for x in range(width):
        if grid[y][x] == "." or grid[y][x] == "#":
            continue
        base_cost = costs[grid[y][x]]
        multiplier = 1 + y + (1000 * x)
        total += (base_cost * multiplier)

print(total)