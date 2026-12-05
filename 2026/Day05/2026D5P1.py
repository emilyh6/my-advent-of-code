#!/usr/bin/env python3
from itertools import product
import re


buttons = []
instructions = []
results = { 0 }
total = 0

def apply_op(product : int, button) -> int:
    if button.startswith("*"):
        return product * int(button[1:])
    elif button.startswith("/"):
        return product // int(button[1:])
    elif "->" in button:
        return int(str(product).replace(button[0], button[-1]))
    elif button == "oct":
        return int(oct(product)[2:])
    elif button == "bksp":
        if product < 10:
            return 0
        return int(str(product)[:-1])
    else:
        return int(str(product) + button)

with open("2026D5.txt", "r") as file:
    buttons = re.findall(r'\[(.*?)\]', file.read())

for length in range(1, 4):
    for combination in product(buttons, repeat=length):
        instructions.append(combination)

for seq in instructions:
    product = 0
    for button in seq:
        product = apply_op(product, button)
    results.add(product)

for item in results:
    total += item
print(total)