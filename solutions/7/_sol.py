import sys
from collections import defaultdict, deque

import cp


def get_map(lines):
    _map = {}
    graph = defaultdict(set)
    indegrees = defaultdict(int)
    betweens = {}
    froms = {}

    for line in lines:
        if "is at" in line:
            loc, coord = line.split(" is at ")
            x, y = map(int, coord.split(","))
            _map[loc] = (x, y)

        elif "is between" in line:
            loc, pair = line.split(" is between ")
            s, e = pair.split(" and ")

            graph[s].add(loc)
            graph[e].add(loc)
            indegrees[loc] += 2
            betweens[loc] = (s, e)
        else:
            loc, rest = line.split(" is ")
            coord, e = rest.split(" from ")
            x, y = map(int, coord.split(","))

            graph[e].add(loc)
            froms[loc] = (e, x, y)
            indegrees[loc] += 1

    q = deque(l for l in graph if not indegrees[l])
    res = []

    while q:
        u = q.popleft()
        res.append(u)

        for v in graph[u]:
            indegrees[v] -= 1

            if not indegrees[v]:
                q.append(v)

    for r in res:
        if r in betweens:
            s, e = betweens[r]

            if s in _map and e in _map:
                x1, y1 = _map[s]
                x2, y2 = _map[e]
                _map[r] = ((x2 + x1) // 2, (y2 + y1) // 2)

        elif r in froms:
            e, x, y = froms[r]

            if e in _map:
                _x, _y = _map[e]
                _map[r] = (_x + x, _y + y)

        else:
            # this is either something already known to us, or an unknown location
            continue

    for k in graph:
        if k not in _map:
            print(k, graph[k], indegrees[k])

    return _map


def p1(lines):
    return get_map(lines)["SHOVEL"]


def p2(lines):
    return get_map(lines)["X"]


def main():
    lines = sys.stdin.read().splitlines()

    print(p1(lines))
    print(p2(lines))


if __name__ == "__main__":
    main()
