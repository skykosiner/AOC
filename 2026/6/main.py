import networkx as nx
import sys

def part1(lines: list[str]):
    graph = nx.Graph()

    for line in lines:
        u_str, neighbors_str = line.strip().split("-")
        u = int(u_str)

        for v_str in neighbors_str.split(","):
            graph.add_edge(u, int(v_str))

    return nx.center(graph)[0]

# I may have guessed this answer and got it right??? yeah I was just messing
# around as a joke, I have no idea what the odds of that are
def part2(lines: list[str]):
    ans = 0
    for line in lines:
        pass
    return ans

lines = sys.stdin.read().splitlines()
print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
