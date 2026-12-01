import re

def extract_ints(s: str) -> list[int]:
    return [int(x) for x in re.findall(r"-?\d+", s)]
