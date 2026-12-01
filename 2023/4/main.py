import sys
from utils import *

def part1(lines):
    id, *nums = extract_ints("Card 1: 41 48 83 | 83 86")
    print(f"id: {id}, nums: {",".join(str(x) for x in nums)}")
    ans = 0
    for line in lines:
        pass
    return ans

def part2(lines):
    ans = 0
    for line in lines:
        pass
    return ans

lines = sys.stdin.read().splitlines()
print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
