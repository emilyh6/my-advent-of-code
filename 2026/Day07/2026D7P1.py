#!/usr/bin/env python3

instructions = {}

with open("2026D7.txt", "r") as file:
    for line in file:
        line = line.strip()

        node, rest = line.split("is")
        node = node.strip()
        instructions[node] = rest


def find_coord(curr):
    intr = instructions[curr]
    if "from" in intr:
        offset, relative = intr.split("from")
        relative = relative.strip()
        x, y = offset.split(",")
        coord = find_coord(relative)
        return (coord[0] + int(x), coord[1] + int(y))
    elif "between" in intr:
        point1, point2 = intr.split("and")
        point1 = point1.replace("between", "").strip()
        point2 = point2.strip()
        coord1 = find_coord(point1)
        coord2 = find_coord(point2)
        return ((coord1[0] + coord2[0]) // 2, (coord1[1] + coord2[1]) // 2)
    elif "at" in intr:
        x, y = intr.split(",")
        x = x.replace("at", "").strip()
        return (int(x), int(y))
    else:
        print(intr)
        return (0,0)

print(find_coord("SHOVEL"))
