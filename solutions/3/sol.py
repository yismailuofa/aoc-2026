import sys


def p1(lines):
    grid = [list(l) for l in lines]
    out = 0

    for i in range(len(grid)):
        hashes = [j for j, c in enumerate(grid[i]) if c == "#"]

        for ii in range(len(hashes)):
            for jj in range(ii + 1, len(hashes)):
                length = hashes[jj] - hashes[ii]

                bottom_l = (
                    i + length < len(grid) and grid[i + length][hashes[ii]] == "#"
                )
                bottom_r = (
                    i + length < len(grid) and grid[i + length][hashes[jj]] == "#"
                )

                if bottom_l and bottom_r:
                    out += 1

    return out


def p2(lines):
    grid = [list(l) for l in lines]
    hashes = []
    out = 0

    for i in range(len(grid)):
        hashes.extend([(i, j) for j, c in enumerate(grid[i]) if c == "#"])

    for i in range(len(hashes)):
        for j in range(i + 1, len(hashes)):
            (ax, ay), (bx, by) = hashes[i], hashes[j]

            # we only want to evaluate a left to right edge
            # we also skip the vertical line case since it double counts our horizontal line
            if ay > by or ax > bx or ay == by:
                continue

            dx = by - ay
            dy = bx - ax

            """
            This subtact is counter intuitive but if you imagine the we are always starting on the top right edge

            then to find the rotated bottom left corner you actually subtract since that corner is "pulled up" in grid arthimetic

            and the case where the square is normal is subtracting nothing since dy is flat
            """
            bottom_l = (
                ax + dx < len(grid) and ay - dy >= 0 and grid[ax + dx][ay - dy] == "#"
            )
            bottom_r = (
                bx + dx < len(grid) and by - dy >= 0 and grid[bx + dx][by - dy] == "#"
            )

            if bottom_l and bottom_r:
                out += 1
    return out


def main():
    lines = sys.stdin.read().splitlines()

    print(p1(lines))
    print(p2(lines))


if __name__ == "__main__":
    main()
