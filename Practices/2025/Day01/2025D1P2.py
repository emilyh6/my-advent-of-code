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

        starting = dial

        if direction == "R":
            dial = (dial + number)
        elif direction == "L":
            dial = (dial - number)

        if dial > MAX:
            see_zeros += int(dial/100)
        elif dial < MIN:
            see_zeros += int(abs(dial/100)) + (0 if starting == 0 else 1)
        elif dial == 0:
            see_zeros += 1
        dial %= 100

    print(see_zeros)