from collections import deque
import sys

import utils

directions = {
    (-1 ,0),
    (1,0),
    (0, -1),
    (0,1),
}

def get_info(map: list[str]):
    shelters = []
    starts = []
    spaces = []

    for x,i in enumerate(map):
        for y,c in enumerate(i):
            p = x,y
            if c == "@":
                starts.append(p)
            if c == "S":
                shelters.append(p)
            if c in ".S@":
                spaces.append(p)

    return starts, shelters, spaces

add = lambda *ps: tuple(map(sum, zip(*ps)))
adj = lambda p: [add(p,d) for d in directions]

def solve_cost(starts, spaces):
    c = dict.fromkeys(spaces, float("inf"))
    for p in starts:
        c[p] = 0
    q = deque(n for p in starts for n in adj(p))

    while q:
        p = q.popleft()
        if p not in c: continue
        new_c = min(c.get(a,float("inf")) for a in adj(p)) + 1
        if new_c < c[p]:
            c[p] = new_c
            q.extend(adj(p))

    return c

def solve(starts, shelters, spaces):
    costs = solve_cost(starts, spaces)
    return list(map(costs.get, shelters))

def part1(lines: list[str]):
    ans = 1
    map = [[]]
    for line in lines:
        if not line:
            map.append([])
        else:
            map[-1].append(line)

    for m in map:
        ans *= sum(solve(*get_info(m)))

    return ans

def part2(lines: list[str]):
    ans = 0
    for line in lines:
        pass
    return ans

lines = sys.stdin.read().splitlines()
print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
