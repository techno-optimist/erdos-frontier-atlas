"""Exact checks for polarize.md and last_mean.md. Python 3.9+, uses slots.py."""
from collections import Counter
from fractions import Fraction
from math import comb
from pathlib import Path
from runpy import run_path


slots = run_path(str(Path(__file__).with_name("slots.py")))
catalogue, greedy, subdivision, sizes, stats = (
    slots[k] for k in ("catalogue", "greedy", "subdivision", "sizes", "stats"))


def require(test, detail):
    if not test:
        raise ValueError(detail)


def indexed(tree):
    """Label a rooted tuple and return degrees and edges as endpoint masks."""
    degrees, masks = [], []

    def visit(node, parent=None):
        i = len(degrees)
        degrees.append(len(node) + int(parent is not None))
        if parent is not None:
            masks.append((1 << parent) | (1 << i))
        for child in node:
            visit(child, i)
    visit(tree)
    return tuple(sorted(degrees, reverse=True)), masks


def from_degrees(seq):
    k = 1
    children = []
    for i, degree in enumerate(seq):
        e = k + degree - int(i != 0)
        require(i < k <= e <= len(seq), "breadth-first list")
        children.append(range(k, e))
        k = e
    require(k == len(seq), "degree sum")

    def rooted(i):
        return tuple(rooted(c) for c in children[i])
    return rooted(0)


def count(tree):
    """Choose edges first and complete the vertex set arbitrarily."""
    degrees, edges = indexed(tree)
    n = len(degrees)
    covered = [0]
    for edge in edges:
        covered.extend([v | edge for v in covered])
    groups = Counter((bin(mask).count("1"), bin(v).count("1"))
                     for mask, v in enumerate(covered))
    B = [[0]*(n+1) for _ in range(n+1)]
    for (j, v), k in groups.items():
        for i in range(v, n+1):
            B[i][j] += k * comb(n-v, i-v)
    vacancy = tuple(sum(B[j+d][j] for j in range(n-d+1)) for d in range(n+1))
    require(vacancy[1] == sizes(tree)[1], "single subtree count")
    require(vacancy[::-1] == stats(subdivision(tree))[-1], "joint counts")
    return degrees, tuple(c for row in B for c in row), vacancy[1]


def check_trees():
    instances = tests = 0
    for n, trees in catalogue(12).items():
        data = [count(tree) for tree in trees]
        instances += len(data)
        for seq in sorted({s for s, _, _ in data}):
            expected, target, best = count(from_degrees(seq))
            require(expected == seq, "breadth-first degrees")
            ties = 0
            for s, counts, subtrees in data:
                if s == seq:
                    require(all(u <= v for u, v in zip(counts, target)), "degree list")
                    ties += int(subtrees == best)
                    tests += 1
            require(ties == 1, "degree-list equality")
        for d in range(2, max(3, n)):
            _, target, best = count(greedy(n, d))
            ties = 0
            for seq, counts, subtrees in data:
                if seq[0] <= d:
                    require(all(u <= v for u, v in zip(counts, target)), "degree cap")
                    ties += int(subtrees == best)
                    tests += 1
            require(ties == 1, "degree-cap equality")
    print(f"PASS {instances} trees of orders 1 through 12, {tests} joint comparisons")


def mean(poly, activity):
    """Exact normalized mean with the activity denominator cleared."""
    z, w, denom = 0, 0, 1
    a, b = activity.numerator, activity.denominator
    for k in reversed(range(len(poly))):
        term = poly[k] * denom
        z = a*z + term
        w = a*w + k*term
        denom *= b
    return Fraction(w, (len(poly)-1)*z)


def check_switches():
    tests = 0
    for d in (3, 4, 5, 8, 20, 65):
        previous = Fraction(0)
        old_s, old_p = None, None
        for t in range(39, 66):
            g = greedy(t, d)
            s = sizes(g)[1]
            p = stats(subdivision(g))[-1]
            if t >= 40:
                prediction = Fraction(s*old_s, (t-1)*s - t*old_s)
                lo, hi = prediction*99/100, prediction*101/100
                require(previous < lo < hi, ("brackets overlap", d, t))
                require(mean(p, lo) > mean(old_p, lo), ("lower", d, t))
                require(mean(p, hi) < mean(old_p, hi), ("upper", d, t))
                tests += 1
                previous = hi
            old_s, old_p = s, p
    # At a small order the adjacent winners can be in the wrong order.
    # Neither the separation nor the large-order theorem assumes otherwise.
    a, b, c = (mean(stats(subdivision(greedy(t, 3)))[-1], 56)
               for t in (10, 11, 12))
    require(a < b > c, "small-order countercheck")
    print(f"PASS {tests} disjoint one-percent tie brackets, small-order reversal")


if __name__ == "__main__":
    check_trees()
    check_switches()
