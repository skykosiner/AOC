from itertools import combinations, pairwise, product
import sys


# This is also a really fun one to do!

def part1(lines: list[str]):
    # rules
    # Letter must apear twice in a row
    vowels = ["a", "e", "i", "o", "u"] # must have at least 3
    cant_have = ["ab", "cd", "pq", "xy"]

    good = set()

    for line in lines:
        stop = False
        v = []
        chars = list(line)
        pairs = pairwise(chars)
        for pair in pairs:
            if "".join(pair) in cant_have: # fails as it has a string it can't have
                stop = True

        if stop:
            continue

        for idx, char in enumerate(chars):
            if idx+1 < len(line):
                if char == line[idx+1]:
                    good.add(line)

            if char in vowels:
                v.append(char)

        if len(v) < 3:
            if line in good:
                good.remove(line)

    return len(good)

def not_overlapping(line: str) -> bool:
    pairs_found = {}

    for i in range(len(line)-1):
        pair = line[i:i+2]
        if pair in pairs_found:
            if i - pairs_found[pair] >= 2:
                return True
        else:
            pairs_found[pair] = i

    return False

# This part two took me a while, but it was really fun to solve!
def part2(lines: list[str]):
    ans = 0

    good = set()

    for line in lines:
        if not_overlapping(line):
            print(line)

            chars = list(line)

            for idx, char in enumerate(chars):
                if idx+2 < len(line):
                    if char == line[idx+2]:
                        good.add(line)
                        break

    return len(good)

lines = sys.stdin.read().splitlines()
print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
