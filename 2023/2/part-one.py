import re

CUBE_LIMITS = {"red": 12, "green": 13, "blue": 14}

def is_game_valid(line: str) -> bool:
    matches = re.findall(r"(\d+) (red|green|blue)", line)
    return all(int(count) <= CUBE_LIMITS[color] for count, color in matches)

def main():
    sum = 0

    for line in open(0).read().splitlines():
        id = int(re.search(r"Game (\d+)", line).group(1))

        if is_game_valid(line):
            sum += id
    print(sum)

if __name__ == "__main__":
    main()
