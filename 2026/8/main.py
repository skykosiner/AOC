import re
import sys

def part1(lines: list[str]):
    l = "".join(lines)
    seed, pass_start, pass_len = re.match(r"Seed: (\w+)Password start: (\d+)Password length: (\d+)", l).groups()  # pyright: ignore[reportOptionalMemberAccess]

    curr = 1
    s = seed
    for i in range(1800):
        if i < 2:
            s += s[i:curr][::-1]
            print(i, curr)

        # s += s[i:curr]

        if i >= 2:
            curr = i*2+1
        else:
            curr += 2

        if i >= 2:
            print(i, curr, s[i:curr][::-1])
            s += s[i:curr][::-1]

    print(s[int(pass_start)-1:int(pass_start)-1+int(pass_len)])


    ans = 0
    return ans

def part2(lines: list[str]):
    l = "".join(lines)
    seed, pass_start, pass_len = re.match(r"Seed: (\w+)Password start: (\d+)Password length: (\d+)", l).groups()  # pyright: ignore[reportOptionalMemberAccess]
    ps = int(pass_start)+100000000000000

    curr = 1
    s = seed
    for i in range(100000000010000):
        if i < 2:
            s += s[i:curr][::-1]
            # print(i, curr)

        # s += s[i:curr]

        if i >= 2:
            curr = i*2+1
        else:
            curr += 2

        if i >= 2:
            # print(i, curr, s[i:curr][::-1])
            s += s[i:curr][::-1]
        print(i)

    print(s[ps-1:ps-1+int(pass_len)])


    ans = 0
    return ans

lines = sys.stdin.read().splitlines()
print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
