#!/usr/bin/env python3
lights = {}

def peel():
    global lights
    results = []
    for key, connections in lights.items():
        if len(connections) < 4:
            results.append(key)
    return results

def disconnect_lights(stripped_lights):
    global lights
    new_lights = {}
    for key, connections in lights.items():
        if key in stripped_lights:
            continue
        if len(connections) == 0:
            continue
        new_connections = [
            connection
            for connection in connections
            if connection not in stripped_lights
        ]

        new_lights[key] = new_connections
    lights = new_lights
    


with open("2026D6.txt", "r") as file:
    for line in file:
        line = line.strip()

        node, connectors = line.split("-")
        connectors = [num for num in connectors.split(",")]
        for connection in connectors:
            lights.setdefault(node, []).append(connection)
            lights.setdefault(connection, []).append(node)

while len(lights.keys()) > 1:
    stripped_lights = peel()
    if len(stripped_lights) <= 0:
        break
    disconnect_lights(stripped_lights)

print(lights)