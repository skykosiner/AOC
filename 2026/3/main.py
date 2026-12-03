from itertools import permutations
import sys

def part1(lines: list[str]):
    ans = 0

    n, m = len(lines), len(lines[0])
    trees: dict[tuple[int, int], bool] = {}

    for i in range(n):
        for j in range(len(lines[i])):
            if lines[i][j] == "#":
                trees[(i,j)] = True

    for i in range(n):
        for j in range (m):
            if not trees.get((i,j)):
                continue

            for k in range(1, min(n -i, m -j)):
                if trees.get((i, j + k)) and trees.get((i + k, j)) and trees.get((i + k, k+ j)):
                    ans += 1

    return ans

def part2(lines: list[str]):
    ans = 0
    trees: set[tuple[int, int]] = set()

    for i, row in enumerate(lines):
        for j, char in enumerate(row):
            if char == "#":
                trees.add((i,j))

    for (r1, c1), (r2, c2) in permutations(trees, 2):
        dr = r2-r1
        dc = c2-c1

        p3 = (r1-dc,c1+dr)
        p4 = (r2-dc,c2+dr)

        if p3 in trees and p4 in trees:
            ans += 1

    return ans // 4

lines = sys.stdin.read().splitlines()
print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
