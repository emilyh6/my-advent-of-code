#!/usr/bin/env python3
from collections import deque
from math import hypot


lights = {}
coords = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
#coords = {1: (11, 20), 2: (10, 22), 3: (12, 22)}

def bfs(start, destination):
    queue = deque([(start, 0)])
    visited = {start}

    while queue:
        current, distance = queue.popleft()
        if current == destination:
            return distance

        for neighbour in lights[current]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append((neighbour, distance + 1))
    return -1

def bfs(start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbour in lights[current]:
            if neighbour not in distances:
                distances[neighbour] = distances[current] + 1
                queue.append(neighbour)

    return distances

with open("2026D6.txt", "r") as file:
    for line in file:
        line = line.strip()

        node, connectors = line.split("-")
        node = int(node)
        connectors = [int(num) for num in connectors.split(",")]

        lights.setdefault(node, [])
        for connection in connectors:
            lights.setdefault(connection, [])
            lights.setdefault(node, []).append(connection)
            lights.setdefault(connection, []).append(node)

# 1: (47,30)
# 2: (29,59)
# 3: (56,35)
# print("1 to 2:", bfs(1,2))
# 1 to 2: 47
# dx = -18 and dy = 29
# |-18| + |29| = 47, so all connections laid in a straight line, each wire costing distance of 1
# print("1 to 3:", bfs(1,3))
# 1 to 3: 14
# dx = 9 and dy = 5
# |9| + |5| = 14, connections laid in a straight line and distance of 1 again
# print("2 to 3:", bfs(2,3))
# 2 to 3: 51
# dx = 27 and dy = -24
# |27| + |-24| = 51, straight line and distance of 1 again

corners = [n for n in lights if len(lights[n]) == 2]
A = corners[0]
dA = bfs(A)
others = sorted((c for c in corners if c != A), key=lambda c: dA[c])
B = others[0]
dB = bfs(B)
width = dA[B]

local = {}
for n in lights:
    x = (dA[n] - dB[n] + width) // 2
    local[n] = (x, dA[n] - x)

def make_T(swap, sx, sy):
    def T(p):
        u, v = (p[1], p[0]) if swap else p
        return (sx * u, sy * v)
    return T

found = []
for swap in (False, True):
    for sx in (1, -1):
        for sy in (1, -1):
            T = make_T(swap, sx, sy)
            t1 = T(local[1])
            tx, ty = coords[1][0] - t1[0], coords[1][1] - t1[1]
            if all(T(local[k]) == (coords[k][0] - tx, coords[k][1] - ty)
                   for k in (2, 3)):
                p = T(local[2026])
                found.append((p[0] + tx, p[1] + ty))

print(found)
