import sys
from collections import Counter
from functools import reduce


def p1(lines):
    return reduce(
        lambda x, y: x * y,
        (x for x, _ in Counter(int(x) for x in lines).most_common(3)),
    )


def p2(lines):
    return reduce(
        lambda x, y: x * y,
        (
            x
            for x, _ in sorted(
                Counter(int(x) for x in lines).items(), key=lambda _: _[1]
            )[:3]
        ),
    )


def main():
    lines = sys.stdin.read().splitlines()

    print(p1(lines))
    print(p2(lines))


if __name__ == "__main__":
    main()
