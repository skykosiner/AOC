from collections import defaultdict
from itertools import permutations, product
import sys
import re

# routes = {
#     "London": {"Dublin": 464, "Belfast": 518},
#     "Belfast": {"London": 518, "Dublin": 141},
#     "Dublin": {"London": 464, "Belfast": 141},
# }
#

def solve(lines: list[str]) -> list[int]:
    routes = defaultdict(dict)

    for line in lines:
        to, where, time = re.match(r"^(\w+) to (\w+) = (\d+)", line).groups()
        routes[to][where] = int(time)
        routes[where][to] = int(time)

    dst = []
    for p in permutations(routes):
        dst.append(sum(map(lambda x, y: routes[x][y], p[:-1], p[1:])))

    return dst

def part1(lines: list[str]):
    return min(solve(lines))

def part2(lines: list[str]):
    return max(solve(lines))

lines = sys.stdin.read().splitlines()
print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
