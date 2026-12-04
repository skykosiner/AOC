import sys

def part1(lines: list[str]):
    ans = 0
    seen = []

    for line in lines:
        n = len(line)

        for L in range(1, n+1):
            cycle = [None] * L
            valid = True

            for idx, char in enumerate(line):
                if char != "?":
                    pos = idx % L
                    if cycle[pos] is not None and cycle[pos] != char:
                        valid = False
                        break
                    cycle[pos] = char

            if not valid:
                continue

            if valid:
                fallback = next((c for c in cycle if c is not None), "a")
                result = "".join(c if c is not None else fallback for c in cycle)
                seen.append(result)
                break
    ans = sum([len(x) for x in seen])

    return ans

def part2(lines: list[str]):
    ans = 0
    barcode = "".join(lines)

    n = len(barcode)

    for L in range(1, n+1):
        cycle = [None] * L
        valid = True

        for idx, char in enumerate(barcode):
            if char != "?":
                pos = idx % L
                if cycle[pos] is not None and cycle[pos] != char:
                    valid = False
                    break
                cycle[pos] = char

        if not valid:
            continue

        if valid:
            fallback = next((c for c in cycle if c is not None), "a")
            result = "".join(c if c is not None else fallback for c in cycle)
            ans = len(result)
            break
    return ans

lines = sys.stdin.read().splitlines()
print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
