"""Two-mark construction of rooted-double.md. Run python3 -IB rooted_double.py."""

from itertools import combinations, product
from collections import Counter
from typing import NamedTuple


class Row(NamedTuple):
    center: int
    mark: int
    root_side: tuple
    far_side: tuple
    root: int

    def edges(self):
        yield self.center, self.mark
        for w in self.root_side:
            yield self.center, w
        for w in self.far_side:
            yield self.mark, w


def check(test):
    if not test:
        raise ArithmeticError("double-star construction failed")


def pack(spec):
    """spec[i] = (leaves opposite root, is root a leaf), for i >= 3.
    Zero opposite leaves means a star whose marked leaf is counted separately.
    Order two has root 1. Return the singleton and all rows of order >= 3.
    """
    n = len(spec) - 1
    if n == 2:
        return 2, {}
    k = max(i for i in range(3, n + 1) if spec[i][0] == 0)
    small = spec[:k] + [(a - 1, leaf) for a, leaf in spec[k + 1:]]
    singleton, old = pack(small)
    marks = {r.mark for r in old.values()}
    extra, = set(range(1, n)) - marks - {singleton}
    used = set()
    rows = {}
    for i, row in old.items():
        if i < k:
            rows[i] = row
        else:
            used.add(row.mark)
            rows[i + 1] = row._replace(far_side=row.far_side + (n,))
    own = tuple(sorted(set(range(1, n)) - used - {extra}))
    leaf = spec[k][1]
    rows[k] = Row(n, extra, own, (), singleton if leaf else n)
    return (n if leaf else singleton), rows


def verify(spec, singleton, rows):
    n = len(spec) - 1
    labels = set(range(1, n + 1))
    check(set(rows) == set(range(3, n + 1)))
    roots = {1, singleton}
    marks = {singleton}
    edges = Counter({(1, 2): 1})
    for i, r in rows.items():
        a, leaf = spec[i]
        check(len(r.far_side) == a and len(r.root_side) == i - 2 - a)
        vertices = {r.center, r.mark, *r.root_side, *r.far_side}
        check(len(vertices) == i and vertices <= labels)
        check(r.root in r.root_side if leaf else r.root == r.center)
        roots.add(r.root)
        marks.add(r.mark)
        for u, v in r.edges():
            edges[tuple(sorted((u, v)))] += 1
    check(roots == labels and len(marks) == n - 1)
    check(edges == Counter(combinations(range(1, n + 1), 2)))


def main():
    cases = Counter()
    for n in range(2, 9):
        options = [product(range(i - 2), (False, True)) for i in range(3, n + 1)]
        for data in product(*options):
            spec = [None] * 3 + list(data)
            verify(spec, *pack(spec))
            cases[n] += 1
    print("rooted lists by final order", dict(cases))
    print("total", sum(cases.values()))


if __name__ == "__main__":
    main()
