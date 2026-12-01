from collections import Counter
import heapq
from operator import itemgetter
import sys

def least_common(array, to_find=None):
    counter = Counter(array)
    if to_find is None:
        return sorted(counter.items(), key=itemgetter(1), reverse=False)
    return heapq.nsmallest(to_find, counter.items(), key=itemgetter(1))

def part1(lines):
    ans = 0

    count = Counter(lines).most_common(3)
    ans = int(count[0][0])*int(count[1][0])*int(count[2][0])

    return ans

def part2(lines):
    ans = 0

    count = least_common(lines, 3)
    ans = int(count[0][0])*int(count[1][0])*int(count[2][0])

    return ans

lines = sys.stdin.read().splitlines()
print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
