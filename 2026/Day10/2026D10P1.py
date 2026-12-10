#!/usr/bin/env python3
from collections import deque

import numpy as np
from scipy.optimize import linear_sum_assignment

maps = []
total = 1

def bfs(map, start):
    h, w = len(map), len(map[0])
    dist = {start: 0}
    q = deque([start])
    while q:
        y, x = q.popleft()
        for dy, dx in ((-1,0),(1,0),(0,-1),(0,1)):
            ny, nx = y + dy, x + dx
            if (0 <= ny < h and 0 <= nx < w
                    and map[ny][nx] != "#"
                    and (ny, nx) not in dist):
                dist[(ny, nx)] = dist[(y, x)] + 1
                q.append((ny, nx))
    return dist

def region_cost(map):
    robots = [(y, x) for y, row in enumerate(map) for x, ch in enumerate(row) if ch == "@"]
    shelters = [(y, x) for y, row in enumerate(map) for x, ch in enumerate(row) if ch == "S"]

    BIG = 10**9
    dist_matrix = []
    for r in robots:
        d = bfs(map, r)
        dist_matrix.append([d.get(s, BIG) for s in shelters])
    return dist_matrix


with open("2026D10.txt", "r") as file:
    grid = []
    for line in file:
        line = line.strip()
        if not line:
            maps.append(grid)
            grid = []
            continue

        grid.append(list(line))
    maps.append(grid)

for map in maps:
    cost = np.array(region_cost(map))
    r, c = linear_sum_assignment(cost)
    total *= cost[r, c].sum()

print(total)

