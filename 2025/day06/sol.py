#!/usr/bin/env python3

import math
from os import path


with open(path.join(path.dirname(__file__), "input.txt")) as file:
    lines = file.read().splitlines()

    part1 = 0
    problems = [line.split() for line in lines]

    for i in range(len(problems[0])):
        numbers = [int(problems[j][i]) for j in range(len(problems) - 1)]
        if problems[-1][i] == "*":
            part1 += math.prod(numbers)
        else:
            part1 += sum(numbers)

    print("Part 1:", part1)

    part2 = 0
    curr_op = ""
    curr = 0
    for i in range(len(lines[0])):
        if lines[-1][i] != " ":
            part2 += curr
            curr_op = lines[-1][i]
            curr = 0 if curr_op == "+" else 1
        n = 0
        for j in range(len(lines) - 1):
            if lines[j][i] != " ":
                n = n * 10 + int(lines[j][i])
        if n != 0:
            if curr_op == "+":
                curr += n
            else:
                curr *= n

    print("Part2:", part2 + curr)
