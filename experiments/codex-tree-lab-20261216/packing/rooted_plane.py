"""Ordered tree checks for rooted-plane.md. Python 3.9+, no dependencies."""

from collections import Counter
from functools import lru_cache
from math import comb


def check(ok):
    if not ok:
        raise ArithmeticError("plane-tree check failed")


def catalan(n):
    return comb(2 * n, n) // (n + 1)


@lru_cache(None)
def trees(n):
    if n == 1:
        return ((),)
    return tuple((first,) + rest
                 for m in range(1, n)
                 for first in trees(m)
                 for rest in trees(n - m))


def shift(t):
    """Root at the next corner along the contour."""
    return t[0] + (t[1:],) if t else t


@lru_cache(None)
def unordered(t):
    return tuple(sorted(unordered(child) for child in t))


def direct(t):
    degrees = []
    paths = Counter()
    orbits = Counter()
    vertices = []

    def visit(u, path, orbit):
        path += (u,)
        orbit += (unordered(u),)
        paths[path] += 1
        orbits[orbit] += 1
        degrees.append(u.count(()))
        v = len(vertices)
        vertices.append([])
        for child in u:
            w = visit(child, path, orbit)
            vertices[v].append(w)
            vertices[w].append(v)
        return v

    visit(t, (), ())

    def shape(v, parent):
        return tuple(sorted(shape(w, v) for w in vertices[v] if w != parent))

    free = Counter(shape(v, None) for v in range(len(vertices)))
    x = (max(degrees), max(paths.values()), max(orbits.values()), max(free.values()))
    check(x == tuple(sorted(x)))
    return x, degrees


def lagrange(n, h, j):
    """[z^n u^j] A in (2), directly by integer polynomial multiplication."""
    maximum = n - j * (h + 1)
    if maximum < 0:
        return 0
    # B=1/(1-T+z), where [z^m]T=Cat(m-1)
    B = [1]
    for m in range(1, maximum + 1):
        B.append(sum(catalan(i - 1) * B[m-i] for i in range(2, m + 1)))
    power = [1] + [0] * maximum
    total = 0
    for k in range(1, h * j + j):
        power = [sum(B[i] * power[m-i] for i in range(m + 1))
                 for m in range(maximum + 1)]
        if k < h * j:
            continue
        b = k - h * j
        a = j - 1 - b
        # Coefficients of (1-4z)^(-(j+a)/2)
        delta = [1]
        for m in range(maximum):
            top = 2 * (j + a + 2 * m) * delta[-1]
            check(top % (m + 1) == 0)
            delta.append(top // (m + 1))
        term = sum(c * d for c, d in zip(power, reversed(delta)))
        total += comb(j + a - 1, a) * comb(h * j + b - 1, b) * term
    check(total % j == 0)
    return total // j


def avoid(limit, h):
    """A=A(z,-1), B=(1-A+z)^(-h). Compute both coefficient lists."""
    A, B = [0, 1], [1, 0]
    for k in range(2, limit + 1):
        a = sum(A[j] * A[k-j] for j in range(1, k))
        if k >= h + 1:
            a -= B[k-h-1]
        A.append(a)
        b = sum((k + (h - 1) * j) * A[j] * B[k-j]
                for j in range(2, k + 1))
        check(b % k == 0)
        B.append(b // k)
    return A


def main():
    limit = 11
    checks = total = 0
    data = Counter()
    for n in range(1, limit + 1):
        layer = trees(n)
        check(len(layer) == len(set(layer)) == catalan(n - 1))
        check({shift(t) for t in layer} == set(layer))
        moments = Counter()
        for t in layer:
            values, counts = direct(t)
            data[values] += 1
            total += 1
            for h in range(1, 5):
                marked = sum(j >= h for j in counts)
                check((marked == 0) == (values[0] < h))
                for j in range(1, n + 1):
                    moments[h, j] += comb(marked, j)
        for h in range(1, 5):
            for j in range(1, n + 1):
                check(lagrange(n, h, j) == moments[h, j])
                checks += 1
            none = catalan(n - 1) + sum((-1)**j * moments[h, j]
                                        for j in range(1, n + 1))
            check(none == avoid(n, h)[-1])
    print("ordered trees", total, "distinct profiles", len(data))
    print("marked coefficients", checks)
    print("N, h and floor(10^6 Pr(L_N < h))")
    for h in range(3, 7):
        n = 3**h
        print(n, h, 10**6 * avoid(n, h)[-1] // catalan(n - 1))


if __name__ == "__main__":
    main()
