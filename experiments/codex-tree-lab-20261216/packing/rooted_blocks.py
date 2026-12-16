"""Triangular construction of rooted-blocks.md. Run python3 -IB rooted_blocks.py."""

from collections import Counter
from itertools import combinations, product
from random import Random
from typing import NamedTuple


class Row(NamedTuple):
    center: int
    spokes: tuple
    marks: tuple
    arms: tuple


def check(test):
    if not test:
        raise ArithmeticError("block construction failed")


def pack(d, depth, leaf):
    """depth has one entry per block, leaf[i] indicates a base-star leaf root."""
    n = d * len(depth)
    if n == d:
        rows = {}
        top = d
        fresh = list(range(1, d + 1))
        available = d
        spare = []
        used = [set() for x in fresh]
    else:
        block = max(i for i, a in enumerate(depth) if not a)
        top = d * (block + 1)
        smaller = depth[:block] + [a - 1 for a in depth[block + 1:]]
        singleton, old, spare = pack(d, smaller, leaf[:top - d + 1] + leaf[top + 1:])
        available = singleton
        fresh = list(range(n - d + 1, n + 1))
        rows = {}
        used = [set() for x in fresh]
        for i, row in old.items():
            if i <= top - d:
                rows[i] = row
            else:
                for j, v in enumerate(row.marks):
                    used[j].add(v)
                rows[i + d] = row._replace(arms=row.arms + (tuple(fresh),))
    roots = [None] * d
    for j in range(d - 1, -1, -1):
        i = top - j
        if i == 1:
            continue
        center = fresh[j]
        if leaf[i]:
            roots[j] = available
            available = center
        else:
            roots[j] = center
        spokes = tuple(sorted(set(range(1, n - d + 1)) - used[j])) + tuple(fresh[j + 1:])
        markers = (roots[j:] + spare[1:j + 1])[:min(d, i - 1)]
        rows[i] = Row(center, spokes, tuple(markers), ())
    return available, rows, [available] + roots[:d - 1]


def verify(d, depth, leaf, singleton, rows, spare):
    """Read off the star and its arms. Test ordinary, marked and extended edge sets."""
    n = d * len(depth)
    labels = set(range(1, n + 1))
    check(set(rows) == set(range(2, n + 1)))
    check(singleton == spare[0])
    edges = Counter()

    def add(u, v):
        edges[tuple(sorted((u, v)))] += 1

    columns = [set() for _ in range(d)]
    for i, row in rows.items():
        base = {row.center, *row.spokes}
        check(len(row.arms) == depth[(i - 1) // d])
        check(len(row.spokes) + 1 + d * len(row.arms) == i)
        check(len(row.marks) == len(set(row.marks)) == min(i - 1, d))
        check(set(row.marks) <= base)
        check((row.marks[0] != row.center) == leaf[i])
        check(row.center not in row.marks[1:])
        for v in row.spokes:
            add(row.center, v)
        for j, v in enumerate(row.marks):
            columns[j].add(v)
        vertices = base.copy()
        for layer in row.arms:
            check(len(layer) == d)
            vertices.update(layer)
            for j, v in enumerate(layer):
                add(row.marks[j], v)
        check(len(vertices) == i and vertices <= labels)
    check(edges == Counter(combinations(range(1, n + 1), 2)))
    for j, col in enumerate(columns):
        check(len(col) == n - j - 1 and labels - col == set(spare[:j + 1]))
        for v in col:
            add(n + j + 1, v)
        fill = spare[:j + 1] + list(range(n + 1, n + j + 1))
        check(len(fill) == 2 * j + 1)
        for v in fill:
            add(n + j + 1, v)
    check(edges == Counter(combinations(range(1, n + d + 1), 2)))


def main():
    count = 0
    for d, blocks in [(2, 5), (3, 4), (4, 3)]:
        for depths in product(*(range(max(1, b - 1)) for b in range(1, blocks + 1))):
            for flags in product((False, True), repeat=d * blocks - 2):
                data = d, list(depths), [False] * 3 + list(flags)
                verify(*data, *pack(*data))
                count += 1
    print("complete cases", count)
    rng = Random(20261216)
    count = 0
    for d in range(2, 11):
        for blocks in range(1, 10):
            for _ in range(5):
                depths = [rng.randrange(max(1, b - 1)) for b in range(1, blocks + 1)]
                leaf = [False] * 3 + [bool(rng.randrange(2)) for _ in range(d * blocks - 2)]
                data = d, depths, leaf
                verify(*data, *pack(*data))
                count += 1
    print("additional seeded cases", count)


if __name__ == "__main__":
    main()
