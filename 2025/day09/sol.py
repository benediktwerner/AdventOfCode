#!/usr/bin/env python3

from os import path

with open(path.join(path.dirname(__file__), "input.txt")) as file:
    red_tiles = [tuple(map(int, line.split(","))) for line in file.read().splitlines()]

    print(
        "Part 1:",
        max(
            (abs(x - xx) + 1) * (abs(y - yy) + 1)
            for x, y in red_tiles
            for xx, yy in red_tiles
        ),
    )

    blockers = []
    x1, y1 = red_tiles[0]
    for x2, y2 in red_tiles[1:] + red_tiles[:1]:
        if x1 == x2:
            for y in range(min(y1, y2), max(y1, y2), 500):
                blockers.append((x1, y))
        else:
            for x in range(min(x1, x2), max(x1, x2), 500):
                blockers.append((x, y1))
        x1, y1 = x2, y2
    blockers.append((x1, y1))

    print(
        "Part 2:",
        max(
            (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1)
            for x1, y1 in red_tiles
            for x2, y2 in red_tiles
            if all(
                x <= min(x1, x2)
                or x >= max(x1, x2)
                or y <= min(y1, y2)
                or y >= max(y1, y2)
                for x, y in blockers
            )
        ),
    )

    # from turtle import *

    # best_area = 0
    # best_corners = None
    # for x1, y1 in red_tiles:
    #     for x2, y2 in red_tiles:
    #         if all(
    #             x <= min(x1, x2)
    #             or x >= max(x1, x2)
    #             or y <= min(y1, y2)
    #             or y >= max(y1, y2)
    #             for x, y in blockers
    #         ):
    #             area = (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1)
    #             if area > best_area:
    #                 best_area = area
    #                 best_corners = ((x1, y1), (x2, y1), (x2, y2), (x1, y2))

    # tracer(False)
    # penup()
    # a = min(x for x, y in red_tiles)
    # b = max(x for x, y in red_tiles)
    # c = min(y for x, y in red_tiles)
    # d = max(y for x, y in red_tiles)
    # aa = a + (b - a) // 2
    # bb = c + (d - c) // 2
    # red_tiles = [(x - aa, y - bb) for x, y in red_tiles]

    # goto(red_tiles[0][0] / 100, red_tiles[0][1] / 100)
    # pendown()
    # for x, y in red_tiles[1:] + red_tiles[:1]:
    #     goto(x / 100, y / 100)

    # penup()
    # goto((best_corners[0][0] - aa) / 100, (best_corners[0][1] - bb) / 100)
    # begin_fill()
    # pendown()
    # for x, y in best_corners[1:] + best_corners[:1]:
    #     goto((x - aa) / 100, (y - bb) / 100)
    # end_fill()

    # tracer(True)
    # mainloop()
