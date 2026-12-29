#!/usr/bin/env python3

import re
from os import path


def part1(lines: list[str]) -> int:
    acc = 2026
    for line in lines:
        if " if " in line:
            line += " else acc"
        acc = eval(line.replace("acc = ", ""))
    return acc


def part2(lines: list[str]) -> int:
    ranges = {(2026, 2026)}

    for line in reversed(lines):
        if add := re.findall(r"^acc = acc \+ (-?\d+)", line):
            is_add, val = True, int(add[0])
        elif sub := re.findall(r"^acc = (-?\d+) - acc", line):
            is_add, val = False, int(sub[0])
        else:
            assert False, f"Line did not match expected patterns: {line}"

        new_ranges = []
        if cond := re.findall(r"if acc ([<>]) (-?\d+)$", line):
            cond_op, cond_val = cond[0]
            cond_val = int(cond_val)
        else:
            cond_op, cond_val = None, 0

        for start, end in ranges:
            pstart, pend = (start - val, end - val) if is_add else (val - end, val - start)

            if cond_op == "<":
                if pstart < cond_val:
                    new_ranges.append((pstart, min(pend, cond_val - 1)))
                if end >= cond_val:
                    new_ranges.append((max(start, cond_val), end))
            elif cond_op == ">":
                if pend > cond_val:
                    new_ranges.append((max(pstart, cond_val + 1), pend))
                if start <= cond_val:
                    new_ranges.append((start, min(end, cond_val)))
            else:
                new_ranges.append((pstart, pend))

        merged_ranges = []
        for start, end in sorted(new_ranges):
            if merged_ranges and merged_ranges[-1][1] >= start - 1:
                merged_ranges[-1] = (merged_ranges[-1][0], max(merged_ranges[-1][1], end))
            else:
                merged_ranges.append((start, end))
        ranges = merged_ranges

    return sum(end - start + 1 for start, end in ranges)


with open(path.join(path.dirname(__file__), "input.txt")) as file:
    lines = file.read().splitlines()

    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
