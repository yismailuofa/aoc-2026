import sys


def get_cost(barcode):
    for l in range(1, len(barcode)):
        pattern = barcode[:l]
        valid = True

        for i in range(0, len(barcode), l):
            slice = barcode[i : i + l]

            for j in range(len(slice)):
                if pattern[j] == "?" and slice[j] != "?":
                    pattern[j] = slice[j]
                elif pattern[j] != slice[j] and slice[j] != "?":
                    valid = False
                    break

            if not valid:
                break
        else:
            return l

    return len(barcode)


def p1(lines):
    out = 0

    for l in lines:
        barcode = list(l)
        cost = get_cost(barcode)

        out += cost

    return out


def p2(lines):
    barcode = list("".join(lines))

    return get_cost(barcode)


def main():
    lines = sys.stdin.read().splitlines()

    print(p1(lines))
    print(p2(lines))


if __name__ == "__main__":
    main()
