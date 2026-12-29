#!/usr/bin/env python3

import heapq
from collections import deque
from os import path

DIRS = ((0, 1), (0, -1), (1, 0), (-1, 0))


def solve(inp: str) -> tuple[int, int]:
    grid = inp.splitlines()
    part1 = 0

    robots = [(x, y) for y, line in enumerate(grid) for x, c in enumerate(line) if c == "@"]
    goals = [(x, y) for y, line in enumerate(grid) for x, c in enumerate(line) if c == "S"]
    dist_to_shelter = {}

    for x, y in goals:
        todo = deque([(x, y, 0)])
        visited = set([(x, y)])
        while todo:
            x, y, dist = todo.popleft()
            dist_to_shelter[(x, y)] = dist
            if grid[y][x] == "@":
                part1 += dist
            for dx, dy in DIRS:
                nx, ny = x + dx, y + dy
                if grid[ny][nx] == "#":
                    continue
                if (nx, ny) not in visited:
                    visited.add((nx, ny))
                    todo.append((nx, ny, dist + 1))

    todo = [(max(dist_to_shelter[c] for c in robots), 0, tuple(robots))]
    visited = set()

    while todo:
        _, dist, robots_pos = heapq.heappop(todo)

        if robots_pos in visited:
            continue

        visited.add(robots_pos)
        dist += 1

        for dx, dy in DIRS:
            new_robots_pos = []
            in_shelter = 0
            h = 0

            for x, y in robots_pos:
                nx, ny = x + dx, y + dy
                if grid[ny][nx] == "#":
                    nx, ny = x, y

                new_robots_pos.append((nx, ny))
                h = max(h, dist_to_shelter[(nx, ny)])

                if grid[ny][nx] == "S":
                    in_shelter += 1

            if in_shelter == len(robots_pos):
                return part1, dist

            new_robots_pos = tuple(new_robots_pos)
            if new_robots_pos not in visited:
                heapq.heappush(todo, (dist + h, dist, new_robots_pos))

    assert False, "No solution found"


with open(path.join(path.dirname(__file__), "input.txt")) as file:
    part1 = part2 = 1

    for area in file.read().split("\n\n"):
        a, b = solve(area)
        part1 *= a
        part2 *= b

    print("Part 1:", part1)
    print("Part 2:", part2)
