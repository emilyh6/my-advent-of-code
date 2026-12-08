#!/usr/bin/env python3
import numpy as np

instructions = []
known = {}

with open("2026D7.txt", "r") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue

        node, rest = line.split(" is ", 1)
        node, rest = node.strip(), rest.strip()
        if rest.startswith("at"):
            x, y = rest[2:].split(",")
            known[node] = (int(x), int(y))
        elif "from" in rest:
            offset, rel = rest.split("from")
            x, y = offset.split(",")
            instructions.append(("from", node, (rel.strip(), int(x), int(y))))
        elif rest.startswith("between"):
            p1, p2 = rest[len("between"):].split(" and ")
            instructions.append(("between", node, (p1.strip(), p2.strip())))

names = set(known)
for kind, node, data in instructions:
    names.add(node)
    names.update([data[0]] if kind == "from" else data)

unknown = sorted(names - set(known))
index = {n: i for i, n in enumerate(unknown)}
M = len(instructions)

A = np.zeros((M, len(unknown)))
b = np.zeros((2, M))

def put(row, name, coef):
    if name in known:
        b[0, row] -= coef * known[name][0]
        b[1, row] -= coef * known[name][1]
    else:
        A[row, index[name]] += coef

for r, (kind, node, data) in enumerate(instructions):
    if kind == "from":
        rel, dx, dy = data
        put(r, node, 1); put(r, rel, -1)
        b[0, r] += dx; b[1, r] += dy
    else:
        p1, p2 = data
        put(r, node, 2); put(r, p1, -1); put(r, p2, -1)

sol = [np.linalg.lstsq(A, b[d], rcond=None)[0] for d in (0, 1)]

i = index["X"]
print(sol[0][i], sol[1][i])
