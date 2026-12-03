import sys

COLORS = {c: i for i, c in enumerate("roygbv")}


def get_cost(s, e):
    if s == e:
        return len(COLORS)
    elif e > s:
        return e - s
    else:
        return (len(COLORS) - s) + e


def p1(lines):
    positions = list(lines[0])
    dist = 0
    curr = "r"

    for p in positions:
        s, e = COLORS[curr], COLORS[p]

        dist += get_cost(s, e)
        curr = p

    return dist


def p2(lines):
    positions = list(lines[0])
    dist = 0
    curr = "r"

    while positions:
        s = COLORS[curr]

        positions.sort(key=lambda p: get_cost(s, COLORS[p]))
        p = positions.pop()
        e = COLORS[p]

        dist += get_cost(s, e)
        curr = p

    return dist


def main():
    lines = sys.stdin.read().splitlines()

    print(p1(lines))
    print(p2(lines))


if __name__ == "__main__":
    main()
