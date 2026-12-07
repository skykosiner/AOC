import sys

# 5 seconds of run time for both part one and two lol

def part1(lines: list[str]):
    # again for part one this was super fan to solve actually!
    ans = 0
    grid = {}
    for x in range(1000):
        for y in range(1000):
            grid[(x, y)] = False

    for line in lines:
        parts = line.split()
        command = " ".join(parts[:-3])

        start_y, start_x = (int(n) for n in parts[-3].split(","))
        end_y, end_x= (int(n) for n in parts[-1].split(","))

        for x in range(start_x, end_x + 1):
            for y in range(start_y, end_y + 1):
                if command == "turn on":
                    grid[(x, y)] = True
                elif command == "turn off":
                    grid[(x, y)] = False
                elif command == "toggle":
                   grid[(x, y)] = not grid.get((x, y), False)

    for item in grid.values():
       if item:
           ans += 1

    return ans

def part2(lines: list[str]):
    ans = 0
    grid = {}
    for x in range(1000):
        for y in range(1000):
            grid[(x, y)] = 0

    for line in lines:
        parts = line.split()
        command = " ".join(parts[:-3])

        start_y, start_x = (int(n) for n in parts[-3].split(","))
        end_y, end_x= (int(n) for n in parts[-1].split(","))

        for x in range(start_x, end_x + 1):
            for y in range(start_y, end_y + 1):
                if command == "turn on":
                    grid[(x, y)] = grid.get((x, y), 0) + 1
                elif command == "turn off":
                    grid[(x, y)] = max(0, grid[(x,y)] - 1)
                elif command == "toggle":
                   grid[(x, y)] += 2

    return sum(grid.values())

lines = sys.stdin.read().splitlines()
print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
