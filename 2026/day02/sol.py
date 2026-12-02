#!/usr/bin/env python3

from collections import Counter
from os import path

WAYPOINTS = "roygbv"

with open(path.join(path.dirname(__file__), "input.txt")) as file:
    program = file.read().strip()
    pos = part1 = 0

    for c in program:
        n = WAYPOINTS.index(c)
        if n > pos:
            part1 += n - pos
        else:
            part1 += len(WAYPOINTS) + n - pos
        pos = n

    print("Part 1:", part1)

    # Assuming each character appears at least once:
    # - each character generally causes a loop to itself for len(WAYPOINTS) steps
    # - except len(WAYPOINTS) - 1 times that we switch character and take 1 less step
    part2 = len(WAYPOINTS) * len(program) - len(WAYPOINTS) + 1
    print("Part 2:", part2)
