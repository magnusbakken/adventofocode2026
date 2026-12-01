import functools as ft
import operator as op

import pandas as pd

if __package__:
    from .paths import input_path
else:
    from paths import input_path


def lines(filename):
    with open(filename) as f:
        return f.readlines()


def common(filename, use_head):
    ls = lines(filename)
    parsed = list(map(int, ls))
    df = pd.DataFrame(parsed, columns=["amount"])
    counts = df.groupby("amount")["amount"].agg("count")
    ordered = counts.sort_values(axis=0, ascending=False)
    top_three = ordered.head(3) if use_head else ordered.tail(3)
    keys = top_three.keys().to_list()
    multiplied = ft.reduce(op.mul, keys, 1)
    return multiplied


def part1(filename):
    print(common(filename, use_head=True))


def part2(filename):
    print(common(filename, use_head=False))


if __name__ == "__main__":
    filename = input_path(1)
    part1(filename)
    part2(filename)
