import abc
import itertools as it
import re
from typing import Dict, List, Set

if __package__:
    from .paths import input_path
else:
    from paths import input_path


def lines(filename):
    with open(filename) as f:
        return [l.rstrip("\n") for l in f.readlines()]


class Line(abc.ABC):
    def __init__(self, label: str):
        self.label = label

    def __hash__(self):
        return hash(self.label)

    def __repr__(self):
        return f"{self.label} ({self.__class__})"

    @abc.abstractmethod
    def resolve_dependency(self, dep: str, dep_x: int, dep_y: int):
        pass

    @abc.abstractmethod
    def coordinates(self) -> tuple[int, int] | None:
        pass


class SimpleLine(Line):
    def __init__(self, label: str, x: int, y: int):
        super().__init__(label)
        self.x = x
        self.y = y

    def resolve_dependency(self, dep: str, dep_x: int, dep_y: int):
        return super().resolve_dependency(dep, dep_x, dep_y)

    def coordinates(self) -> tuple[int, int] | None:
        return (self.x, self.y)


class DistanceLine(Line):
    def __init__(self, label: str, dist_x: int, dist_y: int, dep: str):
        super().__init__(label)
        self.dist_x = dist_x
        self.dist_y = dist_y
        self.dep = dep
        self.dep_x = None
        self.dep_y = None

    def resolve_dependency(self, dep: str, dep_x: int, dep_y: int):
        if dep == self.dep:
            self.dep_x = dep_x
            self.dep_y = dep_y

    def coordinates(self) -> tuple[int, int] | None:
        if self.dep_x is not None and self.dep_y is not None:
            return (self.dist_x + self.dep_x, self.dist_y + self.dep_y)


class BetweenLine(Line):
    def __init__(self, label: str, dep1: str, dep2: str):
        super().__init__(label)
        self.dep1 = dep1
        self.dep1_x = None
        self.dep1_y = None
        self.dep2 = dep2
        self.dep2_x = None
        self.dep2_y = None

    def resolve_dependency(self, dep: str, dep_x: int, dep_y: int):
        if dep == self.dep1:
            self.dep1_x = dep_x
            self.dep1_y = dep_y
        elif dep == self.dep2:
            self.dep2_x = dep_x
            self.dep2_y = dep_y

    def coordinates(self) -> tuple[int, int] | None:
        if (
            self.dep1_x is not None
            and self.dep1_y is not None
            and self.dep2_x is not None
            and self.dep2_y is not None
        ):
            xs = sorted([self.dep1_x, self.dep2_x])
            ys = sorted([self.dep1_y, self.dep2_y])
            return (xs[1] - (xs[1] - xs[0]) // 2, ys[1] - (ys[1] - ys[0]) // 2)
        else:
            return None


SIMPLE_RE = re.compile(r"(\w+) is at (\d+),(\d+)")
DISTANCE_RE = re.compile(r"(\w+) is ([\+\-]?\d+),([\+\-]?\d+) from (\w+)")
BETWEEN_RE = re.compile(r"(\w+) is between (\w+) and (\w+)")


def parse_line(line: str) -> Line:
    simple = SIMPLE_RE.match(line)
    if simple:
        return SimpleLine(simple.group(1), int(simple.group(2)), int(simple.group(3)))

    distance = DISTANCE_RE.match(line)
    if distance:
        return DistanceLine(
            distance.group(1),
            int(distance.group(2)),
            int(distance.group(3)),
            distance.group(4),
        )

    between = BETWEEN_RE.match(line)
    if between:
        return BetweenLine(between.group(1), between.group(2), between.group(3))

    raise Exception(f"Unable to parse {line}")


def parse(filename: str) -> List[Line]:
    all_lines: List[Line] = []
    for line in lines(filename):
        all_lines.append(parse_line(line))
    return all_lines


def solve(filename, target):
    all_lines = parse(filename)
    resolved: Dict[Line, tuple[int, int]] = {}
    unresolved: Set[Line] = set()

    for line in all_lines:
        resolved_coords = line.coordinates()
        if resolved_coords:
            print(f"- {line} is trivially at {resolved_coords}")
            resolved[line] = resolved_coords
        else:
            unresolved.add(line)

    while target in (line.label for line in unresolved):
        for resolved_line, resolved_coords in list(resolved.items()):
            for unresolved_line in set(unresolved):
                unresolved_line.resolve_dependency(
                    resolved_line.label, *resolved_coords
                )
                now_resolved_coords = unresolved_line.coordinates()
                if now_resolved_coords:
                    print(
                        f"- {unresolved_line} is now resolved to {now_resolved_coords}"
                    )
                    unresolved.remove(unresolved_line)
                    resolved[unresolved_line] = now_resolved_coords
        print(f"still unresolved: {unresolved}")

    shovel_line = next(line for line in all_lines if line.label == "SHOVEL")
    print(shovel_line.coordinates())


def part1(filename):
    solve(filename, target="SHOVEL")


def part2(filename):
    solve(filename, target="X")


if __name__ == "__main__":
    filename = input_path(7)
    part1(filename)
    part2(filename)
