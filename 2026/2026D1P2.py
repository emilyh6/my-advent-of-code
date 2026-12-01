#!/usr/bin/env python3
my_dict = {}

with open("2026D1.txt", "r") as file:
    for line in file:
        line = int(line.strip())

        if line in my_dict:
            my_dict[line] += 1
        else:
            my_dict.update({line: 1})

sorted_asc = dict(sorted(my_dict.items(), key=lambda item: item[1]))

total = list(sorted_asc.keys())[0] * list(sorted_asc.keys())[1] * list(sorted_asc.keys())[2]

print(total)