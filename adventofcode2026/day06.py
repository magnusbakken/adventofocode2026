import math
from typing import Dict, List

if __package__:
    from .paths import input_path
else:
    from paths import input_path


def lines(filename):
    with open(filename) as f:
        return [l.rstrip("\n") for l in f.readlines()]


def build_graph(lines: List[str]) -> Dict[int, List[int]]:
    mapping: Dict[int, List[int]] = {}
    for line in lines:
        parts = line.split("-")
        origin = int(parts[0])
        connections = map(int, parts[1].split(","))
        if origin not in mapping:
            mapping[origin] = []
        for connection in connections:
            mapping[origin].append(connection)
            if connection not in mapping:
                mapping[connection] = []
            mapping[connection].append(origin)
    return mapping


def calculate_depths(mapping: Dict[int, List[int]]) -> Dict[int, int]:
    visited = [False] * (max(mapping) + 1)
    result = {}

    queue = [key for key, value in mapping.items() if len(value) == 2]
    for corner in queue:
        visited[corner] = True
        result[corner] = 0
    depth = 1

    while queue:
        s = queue.pop(0)
        for i in mapping[s]:
            if not visited[i]:
                queue.append(i)
                visited[i] = True
                result[i] = depth
        depth += 1

    return result


def find_edges(mapping: Dict[int, List[int]], corners: List[int]) -> List[List[int]]:
    prev, curr = None, corners[0]
    remaining_corners = corners[:]
    paths = []
    curr_path = [curr]
    while remaining_corners:
        neighbors = mapping[curr]
        if len(neighbors) == 0:
            prev = curr
        else:
            prev, curr = curr, next(
                n
                for n in mapping[curr]
                if n not in (curr, prev) and len(mapping[n]) < 4
            )
        if curr in remaining_corners:
            remaining_corners.remove(curr)
            paths.append(curr_path)
            curr_path = [curr]
        else:
            curr_path.append(curr)
    return paths


def remove_edges(mapping: Dict[int, List[int]], edges: List[List[int]]):
    all_removed = set(edge for path in edges for edge in path)
    new_mapping: Dict[int, List[int]] = {}
    for key, value in mapping.items():
        if key not in all_removed:
            new_mapping[key] = [edge for edge in value if edge not in all_removed]
    return new_mapping


def find_square(mapping: Dict[int, List[int]]) -> Dict[int, tuple[int, int]]:
    results: Dict[int, tuple[int, int]] = {}
    curr_mapping = mapping
    size = int(math.sqrt(len(curr_mapping)))
    corners = [key for key, value in mapping.items() if len(value) == 2]
    ring = 0
    while corners:
        top, right, bottom, left = find_edges(curr_mapping, corners)
        for idx, item in enumerate(top):
            results[item] = (ring, ring + idx)
        for idx, item in enumerate(right):
            results[item] = (ring + idx, size - 1 - ring)
        for idx, item in enumerate(bottom):
            results[item] = (size - 1 - ring, size - 1 - ring - idx)
        for idx, item in enumerate(left):
            results[item] = (size - 1 - ring - idx, ring)

        if len(top) > 1:
            tops = set(mapping[left[-1]]).intersection(mapping[top[1]])
            next_top = next(t for t in tops if t != top[0])
            rights = set(mapping[top[-1]]).intersection(mapping[right[1]])
            next_right = next(r for r in rights if r != right[0])
            bottoms = set(mapping[right[-1]]).intersection(mapping[bottom[1]])
            next_bottom = next(b for b in bottoms if b != bottom[0])
            lefts = set(mapping[bottom[-1]]).intersection(mapping[left[1]])
            next_left = next(l for l in lefts if l != left[0])
            corners = [next_top, next_right, next_bottom, next_left]
        else:
            corners = []

        curr_mapping = remove_edges(curr_mapping, [top, right, bottom, left])
        ring += 1

    return results


def draw_graph(mapping: Dict[int, tuple[int, int]]):
    size = int(math.sqrt(len(mapping)))
    reversed: Dict[tuple[int, int], int] = {}
    for key, value in mapping.items():
        reversed[value] = key
    s = ""
    for x in range(size):
        for y in range(size):
            t = (x, y)
            val = reversed.get(t, 9999)
            s += f"{val:04d}"
            if y < size - 1:
                s += "-"
        if x < size - 1:
            s += "\n" + ("|    " * size) + "\n"
    print(s)


def rotate_once(
    mapping: Dict[int, tuple[int, int]], size: int
) -> Dict[int, tuple[int, int]]:
    new_mapping: Dict[int, tuple[int, int]] = {}
    for key, value in mapping.items():
        x, y = value
        new_mapping[key] = (y, size - x - 1)
    return new_mapping


def reflect(
    mapping: Dict[int, tuple[int, int]], size: int
) -> Dict[int, tuple[int, int]]:
    new_mapping: Dict[int, tuple[int, int]] = {}
    for key, value in mapping.items():
        x, y = value
        new_mapping[key] = (size - x - 1, y)
    return new_mapping


def test_coords(coordinates: Dict[int, tuple[int, int]]):
    # print(draw_graph(coordinates))
    x_offset, y_offset = 47 - coordinates[1][0], 30 - coordinates[1][1]
    x_1, y_1 = coordinates[1]
    x_2, y_2 = coordinates[2]
    x_3, y_3 = coordinates[3]
    coords_1 = (x_1 + x_offset, y_1 + y_offset)
    coords_2 = (x_2 + x_offset, y_2 + y_offset)
    coords_3 = (x_3 + x_offset, y_3 + y_offset)
    if coords_1 == (47, 30) and coords_2 == (29, 59) and coords_3 == (56, 35):
        x_2026, y_2026 = coordinates[2026]
        coords_2026 = (x_2026 + x_offset, y_2026 + y_offset)
        print(coords_2026)


def part1(filename):
    link_counts = build_graph(lines(filename))
    depths = calculate_depths(link_counts)
    max_depth_item, _ = max(
        ((key, value) for key, value in depths.items()), key=lambda x: x[1]
    )
    print(max_depth_item)


def part2(filename):
    link_counts = build_graph(lines(filename))
    coordinates = find_square(link_counts)
    size = int(math.sqrt(len(coordinates)))

    test_coords(coordinates)
    reflected = reflect(coordinates, size)
    test_coords(reflected)

    coordinates = rotate_once(coordinates, size)
    test_coords(coordinates)
    reflected = reflect(coordinates, size)
    test_coords(reflected)

    coordinates = rotate_once(coordinates, size)
    test_coords(coordinates)
    reflected = reflect(coordinates, size)
    test_coords(reflected)

    coordinates = rotate_once(coordinates, size)
    test_coords(coordinates)
    reflected = reflect(coordinates, size)
    test_coords(reflected)


if __name__ == "__main__":
    filename = input_path(6)
    part1(filename)
    part2(filename)
