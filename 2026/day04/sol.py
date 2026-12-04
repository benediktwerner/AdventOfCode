#!/usr/bin/env python3

from os import path


def check(line: str, instr_len: int) -> bool:
    fixed: list[str | None] = [None] * instr_len

    for i in range(instr_len):
        for j in range(i, len(line), instr_len):
            if line[j] == "?":
                continue
            elif fixed[i] is None:
                fixed[i] = line[j]
            elif fixed[i] != line[j]:
                return False

    return True


def solve(barcode: str) -> int:
    for instr_len in range(1, len(barcode) + 1):
        if check(barcode, instr_len):
            return instr_len

    assert False, f"Failed to find instructions for: {barcode}"


with open(path.join(path.dirname(__file__), "input.txt")) as file:
    lines = file.read().splitlines()

    print("Part 1:", sum(solve(b) for b in lines))
    print("Part 2:", solve("".join(lines)))
