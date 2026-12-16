#!/usr/bin/env python3
"""Elementary edge checks for the thirteen-vertex obstruction."""

from collections import Counter
from itertools import combinations, product

FORWARD = (
    set(range(1, 13)),
    {2, 4, 5, 6, 7, 8, 9, 10, 11, 12},
    {3, 5, 6, 7, 8, 10, 11, 12},
    {4, 5, 6, 7, 8, 9},
    {5, 6, 7, 8},
    {6, 7},
)
POSITIVE = ((6, 10, 11, 12, 9, 8, 7),
            (5, 9, 10, 11, 8, 7),
            (7, 11, 9, 10, 4),
            (8, 4, 12, 3),
            (2, 3, 4),
            (1, 12))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def positive():
    edges = {(i, j) for i, row in enumerate(FORWARD) for j in row}
    child = [sum(1 << (j-1) for j in range(1, 13) if (min(i, j), max(i, j)) in edges)
             for i in range(1, 13)]
    require(child == [4090, 3829, 506, 245, 111, 31, 31, 15, 5, 3, 3, 3], "wrong child")
    for t, (hub, *leaves) in zip(range(6, 0, -1), POSITIVE):
        require(len(leaves) == t and len(set(leaves + [hub])) == t + 1, "bad leaves")
        require(min(leaves + [hub]) >= t, "center used as exterior")
        for i, v in enumerate(leaves):
            edges.remove((i, hub))
            edges.remove((i, v))
    require(not edges, "unused edge")


def stars(rows):
    outside = set(range(len(rows), 13))
    for hub in outside.intersection(*rows):
        pools = [(r & outside) - {hub} for r in rows]
        for leaves in product(*pools):
            if len(set(leaves)) == len(rows):
                yield tuple(r - {hub, v} for r, v in zip(rows[:-1], leaves))


def double_stars(rows):
    outside = set(range(len(rows), 13))
    pools = [list(combinations(sorted(r & outside), 2)) for r in rows]
    for pairs in product(*pools):
        if len(set(pairs)) != 5:
            continue
        degrees = Counter(x for edge in pairs for x in edge)
        if sorted(degrees.values()) == [1, 1, 1, 1, 3, 3]:
            # The degree-three vertices must be adjacent. Together they
            # need six incidences and only four can come from leaves.
            yield tuple(r - set(p) for r, p in zip(rows[:-1], pairs))


def negative():
    totals = [0] * 4
    for g in stars(FORWARD):
        totals[0] += 1
        for h in double_stars(g):
            totals[1] += 1
            for k in stars(h):
                totals[2] += 1
                for _ in stars(k):
                    totals[3] += 1
    require(totals[0] == 12 and totals[-1] == 0, "unexpected obstruction counts")
    print("Projected placements through each of four requests", totals)


if __name__ == "__main__":
    positive()
    negative()
