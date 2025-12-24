#!/usr/bin/env python3

from os import path
from collections import defaultdict

with open(path.join(path.dirname(__file__), "input.txt")) as file:
    graph = {}

    for line in file.read().splitlines():
        inp, outs = line.split(": ")
        graph[inp] = outs.split()

    part1 = 0
    counts = {"you": 1}
    while counts:
        new = defaultdict(int)
        for node, count in counts.items():
            for out in graph[node]:
                if out == "out":
                    part1 += count
                else:
                    new[out] += count
        counts = new
    print("Part 1:", part1)

    part2 = 0
    counts = {"svr": [1, 0, 0, 0]}
    while counts:
        new = defaultdict(lambda: [0, 0, 0, 0])
        for node, count in counts.items():
            for out in graph[node]:
                if out == "out":
                    part2 += count[3]
                elif out == "fft":
                    new[out][1] += count[0]
                    new[out][3] += count[2]
                elif out == "dac":
                    new[out][2] += count[0]
                    new[out][3] += count[1]
                else:
                    for i in range(4):
                        new[out][i] += count[i]
        counts = new
    print("Part 2:", part2)
