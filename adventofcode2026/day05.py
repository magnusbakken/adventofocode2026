import itertools as it
from typing import Dict, List

from day05_data import State, Token
from day05_parsing import parse_input

if __package__:
    from .paths import input_path
else:
    from paths import input_path


def text(filename):
    with open(filename) as f:
        return f.read()


def part1(filename):
    operations = parse_input(text(filename))
    solutions: Dict[int, List[List[Token]]] = {0: [[]]}
    for n in range(1, 4):
        for combo in it.product(operations, repeat=n):
            state = State(0)
            for op in combo:
                op.eval(state)
            result = state.value
            if result not in solutions:
                solutions[result] = []
            t: List[Token] = list(combo)
            solutions[result].append(t)
    print(sum(solutions.keys()))


def part2(filename):
    # The algorithm is still pretty fast with deep recursion
    import sys

    sys.setrecursionlimit(10000)

    operations = parse_input(text(filename))
    current_combo = []
    seen = set()

    def rec(state: State, levels=0):
        yield (state.value, tuple(current_combo))
        if state.value in seen:
            return
        seen.add(state.value)

        for op in operations:
            if not op.will_modify(state):
                continue
            new_state = State(state.value)
            op.eval(new_state)
            if new_state.value < 10000:
                current_combo.append(op)
                yield from rec(new_state, levels=levels + 1)
                current_combo.pop()

    solutions: Dict[int, List[List[Token]]] = {}
    for value, ops in rec(State(0)):
        if value not in solutions:
            solutions[value] = []
        solutions[value].append(list(ops))

    print(sum(solutions.keys()))


if __name__ == "__main__":
    filename = input_path(5)
    part1(filename)
    part2(filename)
