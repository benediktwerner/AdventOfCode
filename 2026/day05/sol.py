#!/usr/bin/env python3

import itertools
import math
import operator
import re
from collections import Counter, defaultdict, deque
from copy import deepcopy
from functools import cache
from os import path
from typing import Callable

import pyperclip
from tqdm import tqdm


def parse_button(button: str) -> Callable[[int], int]:
    button = button[1:-1]

    if len(button) == 1:
        arg = int(button)
        return lambda x: x * 10 + arg
    elif button.startswith("*"):
        arg = int(button[1:])
        return lambda x: x * arg
    elif button.startswith("/"):
        arg = int(button[1:])
        return lambda x: x // arg
    elif button[1:3] == "->":
        a, b = button.split("->")
        return lambda x: int(str(x).replace(a, b))
    elif button == "oct":
        return lambda x: int(oct(x)[2:])
    elif button == "bksp":
        return lambda x: x // 10
    else:
        assert False, f"Invalid button: {button}"


def solve(inp: str):
    buttons = {button: parse_button(button) for button in inp.strip().split()}
    reachable = set([0])
    todo: deque[tuple[int, int, tuple[str, ...]]] = deque([(0, 0, ())])
    found = []

    while todo:
        value, steps, path = todo.popleft()
        for button_name, button_func in buttons.items():
            new_value = button_func(value)
            if new_value not in reachable and new_value < 10_000:
                reachable.add(new_value)
                found.append((new_value, path + (button_name,)))
                todo.append((new_value, steps + 1, path + (button_name,)))

    for f in sorted(found):
        print(*f)
    return sum(reachable)


with open(path.join(path.dirname(__file__), "input.txt")) as file:
    buttons = [parse_button(button) for button in file.read().strip().split()]
    reachable1 = set([0])
    reachable2 = set([0])
    todo = deque([(0, 0, True)])

    while todo:
        value, steps, p2 = todo.popleft()
        for button in buttons:
            new_value = button(value)

            if steps < 3 and new_value not in reachable1:
                reachable1.add(new_value)
            if new_p2 := p2 and new_value not in reachable2 and new_value < 10_000:
                reachable2.add(new_value)

            if steps < 2 or new_p2:
                todo.append((new_value, steps + 1, new_p2))

    print("Part 1:", sum(reachable1))
    print("Part 2:", sum(reachable2))
