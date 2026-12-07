from itertools import product
import hashlib
import sys

# This was actually a really fun challange
def part1(lines: list[str]):
    ans = 0

    for i in range(1000000):
        hex = hashlib.md5((lines[0] + str(i)).encode()).hexdigest()
        if hex[:5] == "00000":
            ans = i
            break

    return ans

def part2(lines: list[str]):
    ans = 0

    for i in range(100000000):
        hex = hashlib.md5((lines[0] + str(i)).encode()).hexdigest()
        if hex[:6] == "000000":
            ans = i
            break

    return ans

lines = sys.stdin.read().splitlines()
print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
