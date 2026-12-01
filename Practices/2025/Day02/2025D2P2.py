#!/usr/bin/env python3
start = 0
end = 0
total = 0

with open("2025D2.txt", "r") as file:
    for line in file:
        line = line.strip()

        if not line:
            continue

        start, end = line.split("-")
        
        for i in range(int(start), int(end) + 1):
            digits = str(i)
            length = len(digits)

            if length < 2:
                continue

            half = int(length/2)

            for j in range(1, half + 1):
                #print(digits + ": checking increments of " + str(j))
                first_start = 0
                second_start = j
                second_end = second_start + j
                repeat = True
                if length % j != 0:
                    continue
                while second_end <= length:
                    #print(digits + ": " + digits[first_start:second_start] + " vs " + digits[second_start:second_end])
                    if digits[first_start:second_start] != digits[second_start:second_end]:
                        repeat = False
                        break
                    first_start = second_start
                    second_start = first_start + j
                    second_end = second_start + j
                if repeat:
                    #print(digits)
                    total += i
                    break
                    

    print(total)