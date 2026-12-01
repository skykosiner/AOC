import heapq
import sys
from math import prod
from collections import Counter
from operator import itemgetter

from utils import least_common

def part1(lines):
    ans = 0

    count = Counter(lines).most_common()
    # ans = int(count[0][0])*int(count[1][0])*int(count[2][0])
    ans = prod([int(x[0]) for x in count][:3])

    return ans

def part2(lines):
    ans = 0

    # count = least_common(lines, 3)
    # ans = int(count[0][0])*int(count[1][0])*int(count[2][0])
    count = Counter(lines).most_common()
    ans = prod([int(x[0]) for x in count][-3:])

    return ans

lines = sys.stdin.read().splitlines()
print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
