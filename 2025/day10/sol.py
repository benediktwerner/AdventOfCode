#!/usr/bin/env python3

from os import path
from itertools import count

import z3


with open(path.join(path.dirname(__file__), "input.txt")) as file:
    part1 = part2 = 0

    for line in file.read().splitlines():
        lights, *buttons, joltages = line.split()
        target = sum(1 << i for i, c in enumerate(lights[1:]) if c == "#")
        buttons = [list(map(int, button[1:-1].split(","))) for button in buttons]
        buttons_indicator = [sum(1 << i for i in button) for button in buttons]
        joltages = tuple(map(int, joltages[1:-1].split(",")))

        current = {0}
        for step in count(1):
            new = set()
            for curr in current:
                for button in buttons_indicator:
                    new.add(curr ^ button)
            current = new
            if target in current:
                part1 += step
                break

        s = z3.Optimize()
        presses = [z3.Int(f"p_{i}") for i in range(len(buttons))]
        for p in presses:
            s.add(p >= 0)
        for i, j in enumerate(joltages):
            s.add(
                sum(presses[k] for k, button in enumerate(buttons) if i in button) == j
            )
        s.minimize(sum(presses))

        assert s.check() == z3.sat
        model = s.model()
        part2 += sum(model[p].as_long() for p in presses)

    print("Part 1:", part1)
    print("Part 2:", part2)
