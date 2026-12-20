#!/usr/bin/env python3

import itertools
from os import path

with open(path.join(path.dirname(__file__), "input.txt")) as file:
    known = {}
    todo = []
    deltas = {}
    midpoints = []

    for line in file.read().splitlines():
        name, instr = line.split(" ", maxsplit=1)
        if instr.startswith("is at"):
            *_, coords = instr.split()
            x, y = coords.split(",")
            known[name] = (int(x), int(y))
        elif instr.startswith("is between"):
            *_, a, _, b = instr.split()
            todo.append((name, "between", a, b))
            midpoints.append((name, a, b))
        else:
            _, delta, _, start = instr.split()
            dx, dy = map(int, delta.split(","))
            todo.append((name, "delta", dx, dy, start))
            deltas[start, name] = (dx, dy)
            deltas[name, start] = (-dx, -dy)

    for (m1, a1, b1), (m2, a2, b2) in itertools.combinations(midpoints, 2):
        if (a1, b1) in ((a2, b2), (b2, a2)):
            todo.append((m1, "delta", 0, 0, m2))

        if m1 == m2:
            if a1 == a2:
                todo.append((b1, "delta", 0, 0, b2))
            if a1 == b2:
                todo.append((b1, "delta", 0, 0, a2))
            if b1 == a2:
                todo.append((a1, "delta", 0, 0, b2))
            if b1 == b2:
                todo.append((a1, "delta", 0, 0, a2))

        if (
            (a1, a2) in deltas
            and (b1, b2) in deltas
            and deltas[a1, a2] == deltas[b1, b2]
        ):
            todo.append((m2, "delta", *deltas[a1, a2], m1))
        if (
            (a1, b2) in deltas
            and (b1, a2) in deltas
            and deltas[a1, b2] == deltas[b1, a2]
        ):
            todo.append((m2, "delta", *deltas[a1, b2], m1))

    while "SHOVEL" not in known or "X" not in known:
        remaining = []
        for item in todo:
            name, typ, *args = item
            if typ == "between":
                a, b = args
                if a in known and b in known:
                    x1, y1 = known[a]
                    x2, y2 = known[b]
                    known[name] = ((x1 + x2) / 2, (y1 + y2) / 2)
                elif name in known and a in known:
                    x1, y1 = known[name]
                    x2, y2 = known[a]
                    known[b] = (2 * x1 - x2, 2 * y1 - y2)
                elif name in known and b in known:
                    x1, y1 = known[name]
                    x2, y2 = known[b]
                    known[a] = (2 * x1 - x2, 2 * y1 - y2)
                # elif name in known and (a, b) in deltas:
                #     dx, dy = deltas[a, b]
                #     x1, y1 = known[name]
                #     known[a] = (x1 - dx / 2, y1 - dy / 2)
                #     known[b] = (x1 + dx / 2, y1 + dy / 2)
                # elif a in known and (name, b) in deltas:
                #     dx, dy = deltas[name, b]
                #     x1, y1 = known[a]
                #     known[name] = (x1 - dx / 2, y1 - dy / 2)
                #     known[b] = (x1 + dx / 2, y1 + dy / 2)
                # elif b in known and (name, a) in deltas:
                #     dx, dy = deltas[name, a]
                #     x1, y1 = known[b]
                #     known[name] = (x1 - dx / 2, y1 - dy / 2)
                #     known[a] = (x1 + dx / 2, y1 + dy / 2)
                else:
                    remaining.append(item)
            elif typ == "delta":
                dx, dy, start = args
                if start in known:
                    x, y = known[start]
                    known[name] = (x + dx, y + dy)
                elif name in known:
                    x, y = known[name]
                    known[start] = (x - dx, y - dy)
                else:
                    remaining.append(item)

        assert todo != remaining, "No progress made, stuck in loop"
        todo = remaining

    print("Part 1:", ",".join(map(str, map(int, known["SHOVEL"]))))
    print("Part 2:", ",".join(map(str, map(int, known["X"]))))
