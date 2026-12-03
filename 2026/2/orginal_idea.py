import sys
from typing import Counter

points = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5
}
lines = sys.stdin.read().splitlines()

ans = 0
curr = 0
c = Counter()
for line in lines:
    for i in line:
        c[i]+=1
        x = points[i]

        if x <= curr:
            ans+=(6-curr+x)
            print(f"x <= curr cur: {curr}, x: {x}")
        else:
            print(f"cur: {curr}, x: {x}")
            ans+=(x-curr)
        curr = x

print(ans, c)
