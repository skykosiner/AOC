import heapq
from operator import itemgetter
import re
from typing import Any, Counter

def extract_ints(s: str) -> list[int]:
    return [int(x) for x in re.findall(r"-?\d+", s)]

def least_common(array: Any, to_find: int | None =None):
    counter = Counter(array)
    if to_find is None:
        return sorted(counter.items(), key=itemgetter(1), reverse=False)
    return heapq.nsmallest(to_find, counter.items(), key=itemgetter(1))

def print_grid(grid: list[list[str]]):
    str = ""

    for g in grid:
        for r in g:
            str += r
        str += "\n"

    print(str)
