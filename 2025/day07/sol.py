#!/usr/bin/env python3

from os import path
from collections import defaultdict


with open(path.join(path.dirname(__file__), "input.txt")) as file:
    part1 = 0

    start, *grid = file.read().splitlines()
    beams = {start.index("S"): 1}

    for line in grid:
        new_beams = defaultdict(int)
        for b, c in beams.items():
            if line[b] == "^":
                new_beams[b - 1] += c
                new_beams[b + 1] += c
                part1 += 1
            else:
                new_beams[b] += c
        beams = new_beams

    print("Part 1:", part1)
    print("Part 2:", sum(beams.values()))
