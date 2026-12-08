from itertools import groupby
import sys

# This was a fun one to figure out!
def part1():
    x = "1113122113"

    for _ in range(40):
        s = ""
        for c, g in groupby(x):
            s += f"{len(list(g))}{c}"
        x = s

    return len(x)

def part2():
    x = "1113122113"

    for _ in range(50):
        s = ""
        for c, g in groupby(x):
            s += f"{len(list(g))}{c}"
        x = s

    return len(x)

print("Part 1:", part1())
print("Part 2:", part2())
