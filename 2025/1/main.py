import re
import sys

lines = sys.stdin.read().split("\n")

def part_one():
    dial = 50
    sum = 0

    for line in lines:
        if line == "":
            break

        num = re.findall(r"[0-9].*", line)
        n = int(num[0])  # pyright: ignore[reportAny]

        if line[0] == "L":
            print(n)
            dial += n
        elif line[0] == "R":
            dial -= n

        dial = (dial+100)%100
        if dial == 0:
            sum += 1

    print(sum)

def part_two():

def main():
    part_one()
    part_two()

if __name__ == "__main__":
    main()
