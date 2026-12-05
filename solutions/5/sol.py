import sys


def evaluate(n, ops):
    for op in ops:
        if op == "bksp":
            n = int(str(n)[:-1] or "0")
        elif op == "oct":
            n = int(f"{n:o}")
        elif "->" in op:
            a, b = op.split("->")
            n = int(str(n).replace(a, b))
        elif "/" in op:
            n //= int(op[1:])
        elif "*" in op:
            n *= int(op[1:])
        else:
            n = int(f"{n}{op}")

    return n


def p1(lines):
    buttons = ["".join(l[1:-1]) for l in lines[0].split()]
    numbers = set()

    def dfs(ops):
        if len(ops) > 3:
            return

        numbers.add(evaluate(0, ops))

        for op in buttons:
            dfs(ops + [op])

    dfs([])

    return sum(numbers)


def p2(lines):
    buttons = ["".join(l[1:-1]) for l in lines[0].split()]
    numbers = set()

    ops = [[]]

    while ops:
        curr = ops.pop()
        n = evaluate(0, curr)

        if (len(str(n)) > 4) or (n in numbers):
            continue

        numbers.add(n)

        for op in buttons:
            ops.append(curr + [op])

    return sum(numbers)


def main():
    lines = sys.stdin.read().splitlines()

    print(p1(lines))
    print(p2(lines))


if __name__ == "__main__":
    main()
