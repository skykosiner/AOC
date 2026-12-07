from dataclasses import dataclass
from enum import Enum
import re
import sys
from z3 import Int, Real, Solver, sat


class InstructionType(Enum):
    OFFSET = "offset"
    BETWEEN = "between"

@dataclass
class Instruction:
    type: InstructionType
    source: str | None = None
    offset: tuple[int, int] | None = None
    points: tuple[str, str] | None = None

@dataclass
class Point:
    name: str
    known: bool
    loc: tuple[int, int] | None = None
    instruction: Instruction | None = None

points: list[Point] = []
def get_val(p: str) -> tuple[int, int]:
    point = next((pt for pt in points if pt.name == p), None)
    if point is None:
        available = [pt.name for pt in points]
        raise ValueError(f"'{p}' not found! Available points: {available}")
    if point.known and point.loc:
        return point.loc
    if point.instruction.type == InstructionType.OFFSET:  # pyright: ignore[reportOptionalMemberAccess]
        away = get_val(point.instruction.source)  # pyright: ignore[reportArgumentType, reportOptionalMemberAccess]
        point.loc = (away[0] + point.instruction.offset[0], away[1] + point.instruction.offset[1])  # pyright: ignore[reportOptionalSubscript, reportOptionalMemberAccess]
        point.known = True
        return point.loc
    if point.instruction.type == InstructionType.BETWEEN:  # pyright: ignore[reportOptionalMemberAccess]
        first = get_val(point.instruction.points[0])  # pyright: ignore[reportOptionalSubscript, reportOptionalMemberAccess]
        second = get_val(point.instruction.points[1])  # pyright: ignore[reportOptionalSubscript, reportOptionalMemberAccess]

        point.loc = ((first[0]+second[0]) // 2, (first[1]+second[1]) // 2)
        point.known = True
        return point.loc

    return (0,0)


def part1(lines: list[str]):
    ans = 0

    for r in lines:
        line = r.strip()
        if not line:
            continue

        if " is at " in line:
            name, coords_str = line.split(" is at ", maxsplit=1)
            x, y = map(int, coords_str.split(","))
            points.append(Point(name=name, loc=(x,y), known=True))
        if " from " in line:
            inst = line.split(" ")
            x, y = map(int, inst[2].split(","))
            i = Instruction(type=InstructionType.OFFSET, source=inst[4], offset=(x,y))
            points.append(Point(name=inst[0], known=False, instruction=i))
        if " is between " in line:
            name, inst = line.split(" is between ", maxsplit=1)
            p1, p2 = inst.split(" and ", maxsplit=1)
            i = Instruction(type=InstructionType.BETWEEN, points=(p1, p2))
            points.append(Point(name=name, known=False, instruction=i))

    return get_val("SHOVEL")


pts = {}
def get_point(name: str):
    if name not in pts:
        pts[name] = (Real(f"{name}_x"), Real(f"{name}_y"))
    return pts[name]

def part2(lines: list[str]):
    solver = Solver()

    for i, line in enumerate(lines):
        fixed = re.match(r"^(\w+) is at ([+-]?\d+),([+-]?\d+)$", line)
        offset = re.match(r"^(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)$", line)
        between = re.match(r"^(\w+) is between (\w+) and (\w+)$", line)

        if fixed:
            p, x, y = fixed.groups()
            px, py = get_point(p)
            solver.add(px == int(x), py == int(y))
        elif offset:
            p1, dx, dy, p2 = offset.groups()
            p1x, p1y = get_point(p1)
            p2x, p2y = get_point(p2)
            solver.add(p1x == p2x + int(dx))
            solver.add(p1y == p2y + int(dy))
        elif between:
            p1, p2, p3 = between.groups()
            p1x, p1y = get_point(p1)
            p2x, p2y = get_point(p2)
            p3x, p3y = get_point(p3)

            solver.add(p1x == ((p2x + p3x))/2)
            solver.add(p1y == ((p2y + p3y))/2)


    for px, py in pts.values():
        solver.add(px > 0, py > 0)

    res = {}
    if solver.check() == sat:
        model = solver.model()

        for name, (px, py) in sorted(pts.items()):
            val_x = model[px]
            val_y = model[py]
            res[name] = (val_x, val_y)
    else:
        print("???")

    for point, coords in res.items():
        print(f"{point}: {coords}")

    return 0

lines = sys.stdin.read().splitlines()
print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
