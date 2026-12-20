#!/usr/bin/env python3

from os import path
from z3 import Solver, Int, sat

with open(path.join(path.dirname(__file__), "input.txt")) as file:
    s = Solver()
    v = set()

    for line in file.read().splitlines():
        name, instr = line.split(" ", maxsplit=1)
        v.add(name)

        if instr.startswith("is at"):
            *_, coords = instr.split()
            x, y = map(int, coords.split(","))
            # double coords to allow representing half-steps
            s.add(Int(name + "_x") == 2 * x)
            s.add(Int(name + "_y") == 2 * y)
        elif instr.startswith("is between"):
            *_, a, _, b = instr.split()
            s.add(Int(name + "_x") * 2 == Int(a + "_x") + Int(b + "_x"))
            s.add(Int(name + "_y") * 2 == Int(a + "_y") + Int(b + "_y"))
        else:
            _, delta, _, start = instr.split()
            dx, dy = map(int, delta.split(","))
            s.add(Int(name + "_x") == Int(start + "_x") + 2 * dx)
            s.add(Int(name + "_y") == Int(start + "_y") + 2 * dy)

    assert s.check() == sat

    m = s.model()

    x1 = m[Int("SHOVEL_x")].as_long()  # type: ignore
    y1 = m[Int("SHOVEL_y")].as_long()  # type: ignore
    print(f"Part 1: {x1 // 2},{y1 // 2}")

    x2 = m[Int("X_x")].as_long()  # type: ignore
    y2 = m[Int("X_y")].as_long()  # type: ignore
    print(f"Part 2: {x2 // 2},{y2 // 2}")

    with open(path.join(path.dirname(__file__), "output.txt"), "w") as of:
        for vv in v:
            x = m[Int(vv + "_x")].as_long()  # type: ignore
            y = m[Int(vv + "_y")].as_long()  # type: ignore
            of.write(f"{vv} {x / 2} {y / 2}\n")
