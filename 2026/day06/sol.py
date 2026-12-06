#!/usr/bin/env python3

import re
from collections import defaultdict, deque
from os import path

X1, Y1 = 47, 30
X2, Y2 = 29, 59
X3, Y3 = 56, 35


def rotate(
    coord: dict[int, tuple[int, int]], x: int, y: int
) -> dict[int, tuple[int, int]]:
    return {c: (x - cy + y, cx - x + y) for c, (cx, cy) in coord.items()}


def flip(
    coord: dict[int, tuple[int, int]], x: int, _y: int
) -> dict[int, tuple[int, int]]:
    return {c: (2 * x - cx, cy) for c, (cx, cy) in coord.items()}


with open(path.join(path.dirname(__file__), "input.txt")) as file:
    lines = file.read().splitlines()
    g = defaultdict(set)

    # Parse and build graph

    for line in lines:
        start, *ends = map(int, re.split("[-,]", line))
        for end in ends:
            g[start].add(end)
            g[end].add(start)

    # Find edges

    distance = {}
    for c, ns in g.items():
        if len(ns) < 4:
            distance[c] = 0

    # Compute distances from the edge

    todo = deque(distance.keys())
    while todo:
        c = todo.popleft()
        for n in g[c]:
            if n not in distance:
                distance[n] = distance[c] + 1
                todo.append(n)

    print("Part 1:", max(distance.items(), key=lambda x: x[1])[0])

    size = int(len(g) ** 0.5)
    coord = {}

    # Find a corner and assign it to 0,0

    for c, ns in g.items():
        if len(ns) == 2:
            coord[c] = (0, 0)
            break

    # Assign coordinates around the edges

    dx, dy = 1, 0
    while True:
        for n in g[c]:
            if n not in coord and len(g[n]) < 4:
                coord[n] = (coord[c][0] + dx, coord[c][1] + dy)
                c = n
                break
        else:
            break
        if len(g[c]) == 2:
            dx, dy = {
                (1, 0): (0, 1),
                (0, 1): (-1, 0),
                (-1, 0): (0, -1),
                (0, -1): (1, 0),
            }[dx, dy]

    # Assign remaining coordinates inwards

    todo = deque(coord.keys())
    while todo:
        c = todo.popleft()
        x, y = coord[c]
        d = distance[c]
        for n in g[c]:
            if n not in coord and distance[n] > d:
                topleft = x + y < size
                topright = x > y
                if topleft and topright:  # top
                    dx, dy = 0, 1
                elif topleft:  # left
                    dx, dy = 1, 0
                elif topright:  # right
                    dx, dy = -1, 0
                else:  # bottom
                    dx, dy = 0, -1
                coord[n] = (x + dx, y + dy)
                todo.append(n)

    # Translate to match up with light #1

    x1, y1 = coord[1]
    xoff = X1 - x1
    yoff = Y1 - y1
    coord = {c: (x + xoff, y + yoff) for c, (x, y) in coord.items()}

    # Rotate and flip around #1 until lights #2 and #3 match up as well

    for op in [rotate, rotate, rotate, rotate, flip, rotate, rotate, rotate]:
        coord = op(coord, X1, Y1)
        if coord[2] == (X2, Y2) and coord[3] == (X3, Y3):
            x, y = coord[2026]
            print(f"Part 2: {x},{y}")
            break
