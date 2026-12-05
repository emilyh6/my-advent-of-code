#!/usr/bin/env python3
from itertools import product
import re


buttons = []
instructions = []
results = { 0 }
current_states = {0}
total = 0

def apply_op(product : int, button) -> int:
    output = 0
    if button.startswith("*"):
        output = product * int(button[1:])
    elif button.startswith("/"):
        output = product // int(button[1:])
    elif "->" in button:
        output = int(str(product).replace(button[0], button[-1]))
    elif button == "oct":
        output = int(oct(product)[2:])
    elif button == "bksp":
        if product >= 10:
            output = int(str(product)[:-1])
    else:
        output = int(str(product) + button)

    if len(str(output)) > 4:
        return product
    return output

with open("2026D5.txt", "r") as file:
    buttons = re.findall(r'\[(.*?)\]', file.read())

while current_states:
    next_states = set()

    for state in current_states:
        for button in buttons:
            new_state = apply_op(state, button)
            if new_state not in results and new_state not in current_states:
                next_states.add(new_state)
                results.add(new_state)

    current_states = next_states

for item in results:
    total += item
print(total)