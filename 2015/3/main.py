from math import prod
import sys

directions = {
    "^": (-1 ,0),
    "v": (1,0),
    "<": (0, -1),
    ">": (0,1),
}

def part1(line: str):
    ans = 1

    seen = {(0,0)}
    x, y = 0, 0

    for d in line:
        dx, dy = directions[d]
        x, y = x+dx, y+dy
        if (x,y) not in seen:
            ans += 1
        seen.add((x,y))

    return ans

def part2(line: str):
    ans = 1

    seen = {(0,0)}
    santa_x, santa_y = 0, 0
    robot_x, robot_y = 0, 0

    i = 0
    for d in line:
        i += 1

        dx, dy = directions[d]
        if i%2 == 0:
            robot_x, robot_y = robot_x+dx, robot_y+dy

            if (robot_x,robot_y) not in seen:
                ans += 1
            seen.add((robot_x,robot_y))
        else:
            santa_x, santa_y = santa_x+dx, santa_y+dy

            if (santa_x,santa_y) not in seen:
                ans += 1
            seen.add((santa_x,santa_y))


    return ans

lines = sys.stdin.read().strip()
print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
