import numpy as np

if __package__:
    from .paths import input_path
else:
    from paths import input_path


def lines(filename):
    with open(filename) as f:
        return [l.rstrip("\n") for l in f.readlines()]


def parse(t):
    return np.array([[1 if c == "#" else 0 for c in line] for line in t], dtype=np.bool)


def square_cells(coords, d, r):
    x, y = coords
    return (
        (x, y + r),  # Top left
        (x + r, y + d),  # Top right
        (x + d, y + d - r),  # Bottom right
        (x + d - r, y),  # Bottom left
    )


def all_squares(n, include_rotated):
    for x in range(n - 1):
        for y in range(n - 1):
            if include_rotated:
                for d in (d for d in range(1, n) if x + d < n and y + d < n):
                    for r in range(d):
                        yield ((x, y), d, r)
            else:
                for d in (d for d in range(1, n) if x + d < n and y + d < n):
                    yield ((x, y), d, 0)
        print("{}/{}".format(x, n - 2))


def count_squares(filename, include_rotated):
    board = parse(lines(filename))
    size = board.shape[0]
    total = 0
    seen = set()
    for square, d, rotation in all_squares(size, include_rotated):
        cells = square_cells(square, d, rotation)
        if cells in seen:
            continue
        seen.add(cells)
        if all(x < size and y < size and board[x][y] for x, y in cells):
            total += 1
    return total


def part1(filename):
    print(count_squares(filename, include_rotated=False))


def part2(filename):
    print(count_squares(filename, include_rotated=True))


if __name__ == "__main__":
    filename = input_path(3)
    part1(filename)
    part2(filename)
