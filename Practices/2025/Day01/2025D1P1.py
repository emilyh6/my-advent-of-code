#!/usr/bin/env python3

STARTING_PLACE = 50
MIN = 0
MAX = 99
instructions = []
dial = STARTING_PLACE
see_zeros = 0


with open("2025D1.txt", "r") as file:
    for line in file:
        line = line.strip()

        if not line:
            continue

        direction = line[0]
        number = int(line[1:])

        if direction == "R":
            dial = (dial + number) % 100
        elif direction == "L":
            dial = (dial - number) % 100

        if dial == 0:
            see_zeros += 1

    print(see_zeros)
