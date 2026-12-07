from math import prod
import sys

def part1(lines: list[str]):
    ans = 0

    for line in lines:
        l,w,h = line.split("x")
        ans += (2*int(l)*int(w))+(2*int(w)*int(h))+(2*int(h)*int(l))

        ans += prod(sorted([int(l),int(w),int(h)])[:2])

    return ans

def part2(lines: list[str]):
    ans = 0
    for line in lines:
        l,w,h = line.split("x")
        smallest = sorted([int(l),int(w),int(h)])[:2]
        ans += smallest[0]+smallest[0]+smallest[1]+smallest[1]
        ans += prod([int(l), int(w), int(h)])

    return ans

lines = sys.stdin.read().splitlines()
print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
