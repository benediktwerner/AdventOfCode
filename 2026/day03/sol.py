#!/usr/bin/env python3

from os import path

with open(path.join(path.dirname(__file__), "input.txt")) as file:
    part1 = part2 = 0
    grid = file.read().splitlines()
    width, height = len(grid[0]), len(grid)

    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            if c != "#":
                continue

            for y2 in range(y, height):
                for x2 in range(x + 1, width):
                    if grid[y2][x2] != "#":
                        continue

                    dx = x2 - x
                    dy = y2 - y

                    if all(
                        0 <= xx < width and 0 <= yy < height and grid[yy][xx] == "#"
                        for xx, yy in ((x - dy, y + dx), (x2 - dy, y2 + dx))
                    ):
                        if dy == 0:
                            part1 += 1
                        part2 += 1

    print("Part 1:", part1)
    print("Part 2:", part2)
