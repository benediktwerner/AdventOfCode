#!/usr/bin/env python3

from os import path
import math
from collections import Counter

with open(path.join(path.dirname(__file__), "input.txt")) as file:
    c = Counter(file.read().splitlines())
    print("Part 1:", math.prod([int(x) for x, _ in c.most_common(3)]))
    print("Part 2:", math.prod([int(x) for x, _ in c.most_common()[-3:]]))
