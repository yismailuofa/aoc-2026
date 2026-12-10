import sys


def solve(lines):
    seed = lines[0].split("Seed: ")[1]
    start = int(lines[1].split("Password start: ")[1])
    length = int(lines[2].split("Password length: ")[1])
    cache = {i: c for i, c in enumerate(seed)}

    def block_l(i):
        return i * (i + 1) // 2

    def get_block(i):
        block = 0
        while len(seed) - 1 + block_l(block) < i:
            block += 1

        return block

    def get_idx(i):
        if i in cache:
            return cache[i]

        block = get_block(i)

        offset = i - (len(seed) + block_l(block - 1))
        next_idx = 2 * (block - 1) - offset

        cache[i] = get_idx(next_idx)

        return cache[i]

    out = ""
    for i in range(start - 1, start + length - 1):
        print(i)
        out += get_idx(i)

    return out


def p1(lines):
    return solve(lines)


def p2(lines):
    return solve(lines)


def main():
    lines = sys.stdin.read().splitlines()

    print(p1(lines))
    print(p2(lines))


if __name__ == "__main__":
    main()
