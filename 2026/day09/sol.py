#!/usr/bin/env python3

from z3 import Solver, Int, Bool, Or, And, If, sat
from os import path

LEFTS = {"F", "-", "L"}
RIGHTS = {"7", "-", "J"}
UPS = {"F", "|", "7"}
DOWNS = {"J", "|", "L"}
DIRS = ("up", "right", "down", "left")
BINARY_CONN = {
    0b1010: "F",
    0b1001: "7",
    0b0110: "L",
    0b0101: "J",
    0b1100: "|",
    0b0011: "-",
}
CONN = {
    "F": (False, True, True, False),
    "7": (False, False, True, True),
    "L": (True, True, False, False),
    "J": (True, False, False, True),
    "|": (True, False, True, False),
    "-": (False, True, False, True),
}
DELTAS = {
    "F": ((1, 0), (0, 1)),
    "7": ((-1, 0), (0, 1)),
    "L": ((1, 0), (0, -1)),
    "J": ((-1, 0), (0, -1)),
    "|": ((0, -1), (0, 1)),
    "-": ((-1, 0), (1, 0)),
}
CONNS = "F7LJ|-"
COSTS = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def cost() -> int:
    cost = 0
    for y, line in enumerate(grid):
        for x, c in enumerate(line):
            cost += COSTS.get(c, 0) * (1 + y + x * 1000)
    return cost


with open(path.join(path.dirname(__file__), "input.txt")) as file:
    grid = [list(line) for line in file.read().splitlines()]
    width, height = len(grid[0]), len(grid)

    change = True
    while change:
        change = False
        for y, line in enumerate(grid):
            for x, c in enumerate(line):
                if c != ".":
                    continue

                for add in (set(), {"."}):
                    connections = 0

                    if x > 0 and grid[y][x - 1] in LEFTS | add:
                        connections |= 1
                    if x < width - 1 and grid[y][x + 1] in RIGHTS | add:
                        connections |= 1 << 1
                    if y > 0 and grid[y - 1][x] in UPS | add:
                        connections |= 1 << 2
                    if y < height - 1 and grid[y + 1][x] in DOWNS | add:
                        connections |= 1 << 3

                    if conn := BINARY_CONN.get(connections):
                        change = True
                        grid[y][x] = conn
                        break

    print("Part 1:", cost())

    s = Solver()

    obstacle_count = sum(c == "#" for line in grid for c in line)
    s.add(Int("1_0_num") == 1)
    s.add(Int("0_1_num") == width * height - 1 - obstacle_count)

    for y, line in enumerate(grid):
        for x, c in enumerate(line):
            if x > 0:
                s.add(Bool(f"{x}_{y}_left") == Bool(f"{x - 1}_{y}_right"))
            if y > 0:
                s.add(Bool(f"{x}_{y}_up") == Bool(f"{x}_{y - 1}_down"))
            if cc := CONN.get(c):
                for dir, connected in zip(DIRS, cc):
                    s.add(Bool(f"{x}_{y}_{dir}") == connected)
                (dx1, dy1), (dx2, dy2) = DELTAS[c]
                x1, y1 = x + dx1, y + dy1
                x2, y2 = x + dx2, y + dy2
                if (x, y) not in ((0, 0), (0, 1)):
                    s.add(
                        Or(
                            Int(f"{x}_{y}_num") - Int(f"{x1}_{y1}_num") == 1,
                            Int(f"{x}_{y}_num") - Int(f"{x1}_{y1}_num") == -1,
                        )
                    )
                    s.add(
                        Int(f"{x}_{y}_num") - Int(f"{x1}_{y1}_num")
                        == Int(f"{x2}_{y2}_num") - Int(f"{x}_{y}_num")
                    )
            elif c == "#":
                for dir in DIRS:
                    s.add(Bool(f"{x}_{y}_{dir}") == False)
            elif c == ".":
                if x == 0:
                    s.add(Bool(f"{x}_{y}_left") == False)
                elif x == width - 1:
                    s.add(Bool(f"{x}_{y}_right") == False)
                if y == 0:
                    s.add(Bool(f"{x}_{y}_up") == False)
                elif y == height - 1:
                    s.add(Bool(f"{x}_{y}_down") == False)
                char_var = Int(f"{x}_{y}_char")
                s.add(char_var >= 0)
                s.add(char_var < len(CONN))
                cond = False
                for i in range(len(CONN)):
                    cc = CONNS[i]
                    cond_connections = And(
                        Bool(f"{x}_{y}_{dir}") == connected
                        for dir, connected in zip(DIRS, CONN[cc])
                    )

                    (dx1, dy1), (dx2, dy2) = DELTAS[cc]
                    x1, y1 = x + dx1, y + dy1
                    x2, y2 = x + dx2, y + dy2
                    if (x, y) not in ((0, 0), (0, 1)):
                        cond_num = And(
                            Or(
                                Int(f"{x}_{y}_num") - Int(f"{x1}_{y1}_num") == 1,
                                Int(f"{x}_{y}_num") - Int(f"{x1}_{y1}_num") == -1,
                            ),
                            Int(f"{x}_{y}_num") - Int(f"{x1}_{y1}_num")
                            == Int(f"{x2}_{y2}_num") - Int(f"{x}_{y}_num"),
                        )
                    else:
                        cond_num = True
                    cond = If(
                        char_var == i,
                        And(cond_connections, cond_num),
                        cond,
                    )
                s.add(cond)
            else:
                assert False

    assert s.check() == sat
    m = s.model()

    for y, line in enumerate(grid):
        for x, c in enumerate(line):
            if c == ".":
                grid[y][x] = CONNS[m[Int(f"{x}_{y}_char")].as_long()]  # type: ignore

    print("Part 2:", cost())
