#!/usr/bin/env python3

from os import path

with open(path.join(path.dirname(__file__), "input.txt")) as file:
    inputs = {}
    for line in file.read().splitlines():
        name, instr = line.split(" ", maxsplit=1)
        inputs[name] = instr

    def resolve(name: str) -> tuple[int, int]:
        instr = inputs[name]
        if instr.startswith("is at"):
            *_, coords = instr.split()
            x, y = map(int, coords.split(","))
            return x, y
        elif instr.startswith("is between"):
            *_, a, _, b = instr.split()
            x1, y1 = resolve(a)
            x2, y2 = resolve(b)
            return ((x1 + x2) // 2, (y1 + y2) // 2)
        else:
            _, delta, _, start = instr.split()
            dx, dy = map(int, delta.split(","))
            x, y = resolve(start)
            return (x + dx, y + dy)

    x, y = resolve("SHOVEL")
    print(f"Part 1: {x},{y}")
