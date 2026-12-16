"""Finite arithmetic for constant.md. Run with python3 -IB constant.py."""
from fractions import Fraction as Q
from math import comb
import json


def check(cond, which):
    if not cond:
        raise ValueError(which)


def join(*children):
    # A nested tuple represents a rooted tree, with no sharing of vertices.
    return children


def edges(tree):
    parent = [-1]

    def walk(node, i):
        for child in node:
            j = len(parent)
            parent.append(i)
            walk(child, j)

    walk(tree, 0)
    return parent


def partitions(tree):
    # Enumerate independently of the recursion used in the proof.
    p = edges(tree)
    n = len(p)
    counts = [[0]*(n+1), [0]*(n+1)]
    for word in range(1 << n):
        if not any(word >> i & word >> p[i] & 1 for i in range(1, n)):
            counts[word & 1][bin(word).count("1")] += 1
    return [tuple(row[:max(i for i, v in enumerate(row) if v) + 1])
            for row in counts]


def odds(rows, x):
    v, w = [sum(c*x**j for j, c in enumerate(row)) for row in rows]
    return Q(w, v)


def terminal():
    t = join(join())
    blocks = [t]
    for _ in range(2):
        t = join(join(t, t))
        blocks.append(t)
    polynomials = [partitions(g) for g in blocks]
    sizes = [len(edges(g)) for g in blocks]
    check(sizes == [2, 6, 14], "block sizes")
    for (a, b), r in zip(polynomials, [1, 4, 25]):
        check(len(a) == len(b) and b[-1] == r*a[-1], "tie odds")
    for x in [1, 2, 17, 10**4, 10**9]:
        r = Q(x, 1+x)
        for level, rows in enumerate(polynomials):
            if level:
                r = x*(1+r)**2 / (x+(1+r)**2)
            check(odds(rows, x) == r, "binary recursion")
    return polynomials[-1]


def bracket(rows):
    for j in range(1, 11):
        m = (51*26**j-26)//25
        for side in (Q(1, 2), Q(2)):
            x = side*m**3
            uc = x/((1+x)*(1+x/(1+x/(1+x))))
            r = x*(1+uc)/(1+x+uc)
            w = 1+odds(rows, x)
            for _ in range(j):
                y = w*(1+r)
                r = x*y/(x+y)
            check((r*(1+r)**2-x)*(1-side)>0, "activity bracket")


def mixture():
    # On the open overlap evaluate each shifted three-uniform density
    # by inclusion-exclusion in coordinates divided by u.
    poly = [0]*3
    for sign in (-1, 1):
        for j in range(4):
            y = 3 + sign*2 - 2*j
            if y > 0:
                for i in range(3):
                    poly[i] += (-1)**j * comb(3, j) * comb(2, i) * y**(2-i)
    check(poly == [2, 0, 2], "mixture of translated densities")
    u = Q(3, 4)
    for k in range(8, 30):
        radius = Q(3, 2**k)
        delta = 14*radius
        b = u*u + 14*radius**2/3
        check(0 < delta < u, "support")
        check(2*(b-(u-delta)**2) > 0, "curvature at worst endpoint")
    check(2*u/(3*48*Q(5, 2)) == Q(1, 240), "leading constant")
    # A lower bound for log 26 from the series for twice atanh(25/27).
    x = Q(25, 27)
    lower = sum(2*x**j/j for j in range(1, 161, 2))
    check(lower/240 > Q(1357, 100000), "rounded bound")
    return poly


def check_grid():
    tests = 0
    for s in range(2, 10):
        grid = [1+Q(3*b, 2**s) for b in range(2**s//3+1)]
        check(0 < 2-grid[-1] < Q(3, 2**s), "last gap")
        for j in range(s+1, s+9):
            for k in (2, 9, 15):
                orders = [16*k+7]
                for _ in range(j+2):
                    orders.append(1+2*orders[-1])
                for b, scale in enumerate(grid):
                    small = orders[j-s]
                    big = orders[j-s+2]
                    size = (2**s-1) + b*big + (2**s-b)*small
                    check(1+3*size == 3*(16*k+8)*scale*2**j-2,
                          "mixed size")
                    check((2**s-b + 4*b) == 2**s*scale, "signed projection")
                    tests += 1
    return tests


if __name__ == "__main__":
    rows = terminal()
    bracket(rows)
    print(json.dumps(dict(leading_counts=[r[-1] for r in rows],
                          brackets=10, mixture=mixture(), branches=check_grid())))
