import sys

def part1():
    return sum(len(str[:-1]) - len(eval(str)) for str in open("input"))

def part2():
    return sum((2+str.count("\\") + str.count("\"") for str in open("input")))

lines = sys.stdin.read().splitlines()
print("Part 1:", part1())
print("Part 2:", part2())
