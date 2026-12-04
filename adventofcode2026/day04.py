import itertools as it

if __package__:
    from .paths import input_path
else:
    from paths import input_path


def lines(filename):
    with open(filename) as f:
        return [l.rstrip("\n") for l in f.readlines()]


def get_chunks(input, n):
    return [tuple(input[i : i + n]) for i in range(0, len(input), n)]


def get_successful_chunk(input, n):
    chunks = get_chunks(input, n)
    first = chunks[0]
    for chunk in chunks[1:]:
        for idx in range(n):
            if idx >= len(chunk):
                break
            if first[idx] != chunk[idx]:
                if chunk[idx] == "?":
                    # Continuing
                    pass
                elif first[idx] == "?":
                    first = list(first)
                    first[idx] = chunk[idx]
                    first = tuple(first)
                else:
                    return False, None
    return True, first


def part1(filename):
    l = lines(filename)
    total = 0
    for line in l:
        for chunk_length in range(1, 9):
            success, cemented_chunk = get_successful_chunk(line, chunk_length)
            if success and cemented_chunk is not None:
                total += chunk_length
                break
        else:
            raise Exception("This should never happen")
    print(total)


def part2(filename):
    l = lines(filename)
    all_lines = [inner for outer in l for inner in outer]
    for n in range(1, len(all_lines)):
        success, _ = get_successful_chunk(all_lines, n)
        if success:
            print(n)
            break
    else:
        print("Failed to find result")


if __name__ == "__main__":
    filename = input_path(4)
    part1(filename)
    part2(filename)
