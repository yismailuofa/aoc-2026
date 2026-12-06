import sys
from collections import defaultdict


def make_graph(lines):
    graph = defaultdict(set)
    for l in lines:
        s, end = l.split("-")
        ends = end.split(",")

        for e in ends:
            graph[s].add(e)
            graph[e].add(s)

    return graph


def p1(lines):
    graph = make_graph(lines)

    # quaternary first search (made up it's just bfs but starting the corners)
    curr = [k for k, v in graph.items() if len(v) == 2]
    seen = set(curr)

    while curr:
        nxt = curr.copy()
        curr = []

        for n in nxt:
            for e in graph[n]:
                if e not in seen:
                    curr.append(e)
                    seen.add(e)

        if len(curr) == 1:
            return curr[0]

    raise ValueError("Something is wrong, maybe not a square graph?")


def p2(lines):
    graph = make_graph(lines)
    degrees = {k: len(v) for k, v in graph.items()}
    coords = [("1", 47, 30), ("2", 29, 59), ("3", 56, 35)]
    # coords = [("1", 11, 20), ("2", 10, 22), ("3", 12, 20)]

    def make_grid(start, flip=False):
        first_row = [start]
        seen = {start}

        # create our first row
        while len(first_row) == 1 or degrees[first_row[-1]] > degrees[start]:
            curr = first_row[-1]

            lowest_degree = min(degrees[n] for n in graph[curr] if n not in seen)
            next_node = sorted(
                (
                    n
                    for n in graph[curr]
                    if n not in seen and degrees[n] == lowest_degree
                ),
                reverse=flip,
            )[0]

            first_row.append(next_node)
            seen.add(next_node)

        # construct the rest of the grid based on that first row
        grid = [first_row]
        n = len(first_row)

        for _ in range(n - 1):
            new_row = []

            for c in grid[-1]:
                next_node = next(v for v in graph[c] if v not in seen)
                seen.add(next_node)
                new_row.append(next_node)

            grid.append(new_row)

        return grid

    corners = [k for k, v in degrees.items() if v == 2]
    grids = []
    for corner in corners:
        grids.append(make_grid(corner))
        grids.append(make_grid(corner, flip=True))

    for grid in grids:

        def get_coord(grid, x):
            for i in range(len(grid)):
                for j in range(len(grid[i])):
                    if grid[i][j] == x:
                        return i, j

        valid = True
        for i in range(1, len(coords)):
            k1, _x1, _y1 = coords[0]
            k2, _x2, _y2 = coords[i]

            dx = _x2 - _x1
            dy = _y2 - _y1

            x1, y1 = get_coord(grid, k1)

            x_valid = len(grid) > x1 + dx >= 0
            y_valid = len(grid[0]) > y1 + dy >= 0

            if not x_valid or not y_valid or k2 != grid[x1 + dx][y1 + dy]:
                valid = False
                break

        if valid:
            k1, x1, y1 = coords[0]
            _x1, _y1 = get_coord(grid, k1)
            # _x2, _y2 = get_coord(grid, "7")
            _x2, _y2 = get_coord(grid, "2026")

            dx = _x2 - _x1
            dy = _y2 - _y1

            return x1 + dx, y1 + dy

    raise ValueError("Something is wrong, maybe not a square graph?")


def main():
    lines = sys.stdin.read().splitlines()

    print(p1(lines))
    print(p2(lines))


if __name__ == "__main__":
    main()
