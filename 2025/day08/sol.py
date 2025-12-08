#!/usr/bin/env python3

from networkx import Graph, connected_components, is_connected
from os import path
import math


with open(path.join(path.dirname(__file__), "input.txt")) as file:
    G = Graph()

    distances = []

    for line in file.read().splitlines():
        x, y, z = map(int, line.split(","))

        for xx, yy, zz in G.nodes:
            distances.append(
                ((x - xx) ** 2 + (y - yy) ** 2 + (z - zz) ** 2, (x, y, z), (xx, yy, zz))
            )

        G.add_node((x, y, z))

    distances.sort()
    for _, a, b in distances[:1000]:
        G.add_edge(a, b)

    components = list(connected_components(G))
    components.sort(key=len, reverse=True)

    print("Part 1:", math.prod(map(len, components[:3])))

    for _, a, b in distances[1000:]:
        G.add_edge(a, b)
        if is_connected(G):
            print("Part 2:", a[0] * b[0])
            break
