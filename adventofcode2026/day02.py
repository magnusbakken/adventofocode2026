if __package__:
    from .paths import input_path
else:
    from paths import input_path


def text(filename):
    with open(filename) as f:
        return f.read()


MAPPING = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
SORT_MAPPING = {"r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5}


def diff(curr, next):
    diff = MAPPING[next] - MAPPING[curr]
    return diff if diff > 0 else 6 + diff


def calc(moves):
    total = 0
    pos = "r"
    for c in moves:
        move = diff(pos, c)
        total += move
        pos = c
    return total


def part1(filename):
    print(calc(text(filename)))


def part2(filename):
    t = [c for c in text(filename)]
    t.sort(key=lambda x: SORT_MAPPING[x])
    print(calc(t))


if __name__ == "__main__":
    filename = input_path(2)
    part1(filename)
    part2(filename)
