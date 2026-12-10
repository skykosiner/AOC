import sys

import utils

"""
# in as obsturction, no trace can go thorugh it
. is a damaged trace, a trace should go here but you can't tell what shape
| is a verticale trace, it connects to tiles above and below it
- is a horzintal trace, it connects it's left and right

F connects to the tile below it and to the right
7 connects to the tile below it and to the left

L connects to the tile above it and to the right
J connects to the tile above it and to the left
"""

costs = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11, # Off by one, this was 1
    "J": 13, # Off by one here too, this was 3 not 13...
    ".": 0,
    "#": 0
}

grid: list[list[str]] = []

def get_up(x: int, y: int) -> bool | int:
    if x == 0:
        return False
    elif grid[x-1][y] in "#-LJ":
        return False
    elif grid[x-1][y] in "|F7":
        return True
    else:
        return 2

def get_down(x: int, y: int) -> bool | int:
    if x == len(grid) - 1:
        return False
    elif grid[x+1][y] in "#-F7":
        return False
    elif grid[x+1][y] in "|LJ":
        return True
    else:
        return 2

def get_left(x: int, y: int) -> bool | int:
    if y == 0:
        return False
    elif grid[x][y-1] in "#|7J":
        return False
    elif grid[x][y-1] in "-FL":
        return True
    else:
        return 2

def get_right(x: int, y: int) -> bool | int:
    if y == len(grid[0]) - 1:
        return False
    elif grid[x][y+1] in "#F|L":
        return False
    elif grid[x][y+1] in "-7J":
        return True
    else:
        return 2


def part1(lines: list[str]):
    ans = 0

    for line in lines:
        line = line.strip()
        row = []
        for c in line:
            row.append(c)
        grid.append(row)

    loop = True
    while loop:
        loop = False
        for x in range(0, len(grid)):
            for y in range(0, len(grid[0])):
                if grid[x][y] == ".":
                    up, down, left, right = get_up(x,y), get_down(x,y), get_left(x,y), get_right(x,y)
                    if (up is True and down is True) or (left is False and right is False):
                        grid[x][y] = "|"
                    elif (left is True and right is True) or (up is False and down is False):
                        grid[x][y] = "-"
                    elif (right is True and down is True) or (up is False and left is False):
                        grid[x][y] = "F"
                    elif (left is True and down is True) or (up is False and right is False):
                        grid[x][y] = "7"
                    elif (right is True and up is True) or (down is False and left is False):
                        grid[x][y] = "L"
                    elif (left is True and up is True) or (down is False and right is False):
                        grid[x][y] = "J"
                    if grid[x][y] != ".":
                        loop = True

    for x in range(len(grid)):
        for y in range(len(grid[0])):
            if grid[x][y] in costs:
                ans += costs[grid[x][y]] * (1+x+1000*y)

    return ans

def part2(lines: list[str]):
    areas = []
    for x in range(len(grid)):
        for y in range(len(grid[0])):
            if grid[x][y] == ".":
                areas.append((x,y))
    ans = 0
    for line in lines:
        pass
    return ans

lines = sys.stdin.read().splitlines()
print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
