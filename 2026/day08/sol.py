#!/usr/bin/env python3


import itertools
from os import path
import re


def solve(seed: str, start: int, length: int) -> str:
    start -= 1
    end = start + length
    curr_len = len(seed)
    for i in itertools.count(1):
        curr_len += i
        if end < curr_len:
            break
    iteration_count = i
    mapping = list(range(start, end))
    for i in range(iteration_count, 0, -1):
        for j, m in enumerate(mapping):
            if curr_len - i <= m < curr_len and m >= len(seed):
                mapping[j] = i - 1 + (curr_len - m - 1)
        curr_len -= i
    return "".join(seed[m] for m in mapping)


with open(path.join(path.dirname(__file__), "input.txt")) as file:
    seed, start, length = re.findall(
        r"Seed: (\w+)\nPassword start: (\d+)\nPassword length: (\d+)", file.read()
    )[0]
    start, length = int(start), int(length)

    print("Part 1:", solve(seed, start, length))
    print("Part 2:", solve(seed, start + 100000000000000, length))
