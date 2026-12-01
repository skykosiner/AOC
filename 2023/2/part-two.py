import math
import re

sum = 0

for line in open(0).read().splitlines():
    max_cube = {"red": 0, "green": 0, "blue": 0}
    matches = re.findall(r"(\d+) (red|green|blue)", line)

    for n, val in matches:
        max_cube[val] = max(max_cube[val], int(n))

    sum += math.prod(max_cube.values())

print(sum)
