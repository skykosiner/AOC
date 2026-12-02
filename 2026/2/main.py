from collections import Counter
import sys

wavepoint = "roygbv"

def part1(lines: list[str]):
    ans = 0

    for line in lines:
        for m in list(line):
            while True:
                ans = ans+1
                new = wavepoint[ans%len(wavepoint)]

                if new == m:
                    break

    return ans

def part2(lines: list[str]):
    ans = 0

    count = Counter(char for line in lines for char in line)
    item = ""
    for i in range(count.get("r")):
        item += "r"

    for i in range(count.get("v")):
        item += "v"

    for i in range(count.get("b")):
        item += "b"

    for i in range(count.get("y")):
        item += "y"

    for i in range(count.get("o")):
        item += "o"

    for i in item:
        for m in list(i):
            while True:
                ans = ans+1
                new = wavepoint[ans%len(wavepoint)]

                if new == m:
                    break

    return ans

lines = sys.stdin.read().splitlines()
print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
