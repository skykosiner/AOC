import sys

def part1(lines: list[str]):
    ans = 0

    for line in lines:
        for char in line:
            if char == "(":
                ans += 1
            else:
                ans -= 1

    return ans

def part2(lines: list[str]):
    ans = 0
    count = 0

    for line in lines:
        for idx, char in enumerate(line, 1):
            if char == "(":
                count += 1
            else:
                count -= 1
                if count == -1:
                     ans = idx
                     break

    return ans

lines = sys.stdin.read().splitlines()
print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
