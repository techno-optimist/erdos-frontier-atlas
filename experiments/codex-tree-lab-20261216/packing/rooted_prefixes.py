"""Index a family of rooted path lists. See rooted-prefixes.md. Python 3.9+."""
from math import factorial
from pathlib import Path
from random import Random
import runpy
import sys

PATHS = runpy.run_path(str(Path(__file__).resolve().with_name("walecki.py")))


def check(ok):
    if not ok:
        raise ArithmeticError("prefix packing mismatch")


def f(t):
    return factorial(t//2)*factorial((t+1)//2)


def count(m):
    """Size of the indexed family, including the choice of spanning root."""
    s, r = (m+1)//2, m//2
    return m*f(s)**2*f(r)*f(r+1)


def construct(m, index):
    """Return positions up to reversal and paths that realize them."""
    if m < 1 or not 0 <= index < count(m):
        raise ValueError("index outside family")
    n = 2*m
    available = set(range(n))
    pos = [None] + [0]*n
    paths, tails = {}, {}

    def place(arc, vertex, where):
        j = len(arc)
        available.remove(vertex)
        pos[j] = min(where, j-1-where)
        paths[j] = arc if where == pos[j] else arc[::-1]
        check(paths[j][pos[j]] == vertex)

    def choose(arc, positive, guaranteed):
        nonlocal index
        index, digit = divmod(index, (guaranteed+1)//2)
        choices = {}
        for j, v in enumerate(arc):
            if (v < m) == positive and v in available:
                choices.setdefault(min(j, len(arc)-1-j), (v, j))
        check(len(choices) >= (guaranteed+1)//2)
        place(arc, *list(choices.values())[digit])

    row = PATHS["hamilton"](n, 0)
    index, root = divmod(index, m)
    seat = root if row[root] < m else n-1-root
    check(row[seat] < m)
    place(row, row[seat], seat)
    for j in range(2, m+1):
        a = (j+1)//2
        start = a-1 if j % 2 else -a
        row = PATHS["hamilton"](n, start)
        expected = set(range(j)) if j % 2 else set(range(n-j, n))
        check(set(row[:j]) == expected)
        choose(row[:j], bool(j % 2), a if j % 2 else a+1)
        tails[j] = row[j-1:]
    for j, tail in tails.items():
        remaining = m//2 - j//2 + 1 if j % 2 == 0 else (m+1)//2 - j//2 + 1
        choose(tail, j % 2 == 0, remaining)
    check(index == 0 and len(available) == 1 and min(available) >= m)
    return pos, PATHS["finish"](pos, paths)


def tests():
    total = 0
    for m in range(1, 8):
        found = {tuple(construct(m, i)[0]) for i in range(count(m))}
        check(len(found) == count(m))
        total += len(found)
    print("distinct indexed profiles through n=14", total)
    rng = Random(20261216)
    total = 0
    for m in [*range(8, 31), 41, 60, 81, 100]:
        for i in [0, count(m)-1] + [rng.randrange(count(m)) for _ in range(3)]:
            pos, _ = construct(m, i)
            check(pos[-1] == i % m)
            total += 1
    print("boundary and seeded indices through n=200", total)


if __name__ == "__main__":
    if len(sys.argv) == 1:
        tests()
    else:
        m, index = map(int, sys.argv[1:])
        pos, paths = construct(m, index)
        print("family size", count(m))
        print("positions", *pos[1:])
        for j in sorted(paths):
            print(j, *paths[j])
