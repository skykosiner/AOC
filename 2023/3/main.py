sum = 0

moves = [
	(-1, -1),
	(-1, 0),
	(-1, 1),
	(0, -1),
	(0, 1),
	(1, -1),
	(1, 0),
	(1, 1),
]

grid = {
    (x, y): v
    for y, row in enumerate(open(0).read().splitlines())
    for x, v in enumerate(row.strip())
}

for (x, y), v in grid.items():
    pass
