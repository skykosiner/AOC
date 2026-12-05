from itertools import product
import re
import sys
from typing import Callable

def press(button, screen):
    button_str = str(screen)

    if button.startswith("*"):
        return screen * int(button[1:])
    elif button.startswith("/"):
        return screen // int(button[1:])
    elif "->" in button:
        return int(button_str.replace(*button.split("->")))
    elif button == "oct":
        return int(f"{screen:o}")
    elif button == "bksp":
        return int(button_str[:-1] or 0)
    return int(button_str+button)

def part1(lines: list[str]):
    instructions = re.findall(r"\[(.*?)\]", "".join(lines))

    visited = {0}
    queue = {0}

    for _ in range(3):
        next = set()
        for state in queue:
            for ins in instructions:
                if (res := press(ins, state)) not in visited:
                    next.add(res)

        visited |= next
        queue = next

    return sum(visited)

def part2(lines: list[str]):
    instructions = re.findall(r"\[(.*?)\]", "".join(lines))

    visited = {0}
    queue = [0]

    while queue:
        current = queue.pop()
        for ins in instructions:
            res = press(ins, current)
            if len(str(res)) < 5 and res not in visited:
                visited.add(res)
                queue.append(res)

    return sum(visited)

lines = sys.stdin.read().splitlines()
print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
