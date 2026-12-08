import sys

import cpmpy as cp

# very scuffed but, we need to double everything to represent 0.5 integer division
# otherwise we get off by 1 errors


def f(x):
    return x * 2


def g(x):
    return x // 2


def solve(lines, target):
    m = cp.Model()
    points = {}

    for line in lines:
        if "is at" in line:
            loc, coord = line.split(" is at ")
            x, y = map(int, coord.split(","))

            if loc in points:
                m += points[loc] == [f(x), f(y)]
            else:
                points[loc] = [f(x), f(y)]

        elif "is between" in line:
            loc, pair = line.split(" is between ")
            s, e = pair.split(" and ")

            for p in [loc, s, e]:
                if p not in points:
                    points[p] = cp.intvar(-(10**5), 10**5, name=p, shape=2)

            for i in (0, 1):
                m += (points[s][i] + points[e][i]) == (points[loc][i] * 2)

        else:
            loc, rest = line.split(" is ")
            coord, e = rest.split(" from ")
            x, y = map(int, coord.split(","))

            for p in [loc, e]:
                if p not in points:
                    points[p] = cp.intvar(-(2**31), 2**31, name=p, shape=2)

            m += points[loc][0] == points[e][0] + f(x)
            m += points[loc][1] == points[e][1] + f(y)

    assert m.solve(solver="ortools"), "No solution found!"

    return ",".join(map(str, map(g, points.get(target).value().tolist())))


def p1(lines):
    return solve(lines, "SHOVEL")


def p2(lines):
    return solve(lines, "X")


def main():
    lines = sys.stdin.read().splitlines()

    print(p1(lines))
    print(p2(lines))


if __name__ == "__main__":
    main()
