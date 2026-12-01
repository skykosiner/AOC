import re

def part_one():
    sum = 0
    for l in open(0).read().splitlines():
        sum += int("{}{}".format(re.findall(r"\d", l)[0], re.findall(r"\d", l)[-1]))
    print(sum)

def part_two():
    sum = 0
    for l in open(0).read().splitlines():
        l = l.replace("one", "one1one").replace("two", "two2two").replace("three", "three3three").replace("four", "four4four").replace("five", "five5five").replace("six", "six6six").replace("seven", "seven7seven").replace("eight", "eight8eight").replace("nine", "nine9nine")
        sum += int("{}{}".format(re.findall(r"\d", l)[0], re.findall(r"\d", l)[-1]))
    print(sum)

def main():
    part_one()
    part_two()

if __name__ == "__main__":
    main()
