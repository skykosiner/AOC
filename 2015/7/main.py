from functools import cache
import sys

def solve(lines: list[str]) -> int:
    commands: dict[str, list[str]] = {}

    for line in lines:
        (a, wire) = line.split(" -> ")
        commands[wire] = a.split(" ")

    @cache
    def val(x: str) -> int:
        if x.isdigit():
            return int(x)

        command = commands[x]
        if len(command) == 1:
            return val(command[0])
        if len(command) == 2:
            return ~val(command[1]) & 0xFFFF
        if len(command) == 3:
            match command[1]:
                case "AND":
                    return val(command[0]) & val(command[2])
                case "OR":
                    return val(command[0]) | val(command[2])
                case "LSHIFT":
                    return (val(command[0]) << val(command[2])) & 0xFFFF
                case "RSHIFT":
                    return val(command[0]) >> val(command[2])

    return val("a")


def part1(lines: list[str]):
    return solve(lines)

def part2(lines: list[str]):
    lines.append("3176 -> b")
    return solve(lines)

lines = sys.stdin.read().splitlines()
print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
