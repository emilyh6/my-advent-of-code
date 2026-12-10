#!/usr/bin/env python3
import heapq
from collections import deque

DIRS = ((-1,0),(1,0),(0,-1),(0,1))
maps = []
total = 1

def solve_region(map):
    length = len(map)
    width = len(map[0])
    free = [[map[y][x] != "#" for x in range(width)] for y in range(length)]
    size = length * width

    moves = [[-1] * size for _ in range(4)]
    for y in range(length):
        for x in range(width):
            if not free[y][x]:
                continue
            for d, (dy,dx) in enumerate(DIRS):
                ny = y + dy
                nx = x + dx
                if 0 <= ny < length and 0 <= nx < width and free[ny][nx]:
                    moves[d][y * width + x] = ny * width + nx
    
    robots = tuple(sorted(y * width + x for y in range(length) for x in range(width) if map[y][x] == "@"))
    shelters = [y * width + x for y in range(length) for x in range(width) if map[y][x] == "S"]

    INF = 10**9
    dist = [INF] * size
    queue = deque(shelters)
    for s in shelters:
        dist[s] = 0
    while queue:
        target = queue.popleft()
        for dir in range(4):
            n = moves[dir][target]
            if n != -1 and dist[n] == INF:
                dist[n] = dist[target] + 1
                queue.append(n)
    
    def heur(state):
        return max(dist[pos] for pos in state)
    
    def step(state, d):
        occupied = set(state)
        mv = moves[d]
        new = []

        order = state[::-1] if d in (1,3) else state
        for pos in order:
            target = mv[pos]
            if target != -1 and target not in occupied:
                occupied.remove(pos)
                occupied.add(target)
                new.append(target)
            else:
                new.append(pos)
        return tuple(sorted(new))

    if heur(robots) >= INF:
        return None

    best = {robots: 0}
    heap = [(heur(robots), 0, robots)]
    while heap:
        f, g, state = heapq.heappop(heap)
        if best.get(state, INF) < g:
            continue
        if f == g:
            return g
        for d in range(4):
            next_step = step(state, d)
            ng = g + 1
            if ng < best.get(next_step, INF):
                best[next_step] = ng
                heapq.heappush(heap, (ng + heur(next_step), ng, next_step))
    return None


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
    soln = solve_region(map)
    if soln is not None:
        total *= soln

print(total)