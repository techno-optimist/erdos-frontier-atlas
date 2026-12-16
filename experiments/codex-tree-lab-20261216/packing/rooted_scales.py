"""Integer checks for rooted-scales.md, using rooted.py and rooted_orbits.py."""

from fractions import Fraction
from math import factorial, prod
from pathlib import Path
from runpy import run_path


def check(ok):
    if not ok:
        raise ArithmeticError("scale check failed")


def factors(t):
    if t == 1:
        yield ()
        return
    for b in range(2, t + 1):
        if t % b == 0:
            for rest in factors(t // b):
                yield (b,) + rest


def optimal(t):
    parts = []
    for p in range(2, t + 1):
        while t % p == 0:
            parts.append(p)
            t //= p
    twos = parts.count(2)
    parts = [p for p in parts if p != 2]
    score = lambda p: (10 if p == 2 else (1 if p == 4 else p))
    return tuple(sorted(parts + [2] * (twos % 2) + [4] * (twos // 2),
                        key=score, reverse=True))


def cost(parts):
    """Pair (k,v) with cost k + log v."""
    k, v, prefix = 0, 1, 1
    for p in parts:
        k += prefix * p
        v *= factorial(p) ** prefix
        prefix *= p
    return k, v


def less(x, y):
    """Prove x < y for two cost pairs using the factorial series for e."""
    a, m = x
    b, n = y
    if a == b:
        return m < n
    # 1/(24+i)! <= 1/(24! 25^i) after term 24, with strictness for i>1.
    d = factorial(24)
    lo = sum(d // factorial(i) for i in range(25))
    hi = lo + 1
    if a > b:
        return m * hi**(a-b) < n * d**(a-b)
    return m * d**(b-a) < n * lo**(b-a)


def strip(t):
    while t % 4 == 0:
        t //= 4
    return t


def arithmetic():
    count = 0
    for t in range(2, 161):
        chosen = optimal(t)
        check(prod(chosen) == t)
        x = cost(chosen)
        for candidate in factors(t):
            check(candidate == chosen or less(x, cost(candidate)))
            count += 1
        # 3 * [cost - C(t-1)] vanishes exactly at powers of four.
        ideal = (4 * (t - 1), 24 ** (t - 1))
        actual = (3 * x[0], x[1] ** 3)
        check(ideal == actual if strip(t) == 1 else less(ideal, actual))
    print("ordered factorizations", count)
    count = 0
    for j in range(1, 9):
        m = 4**j
        y = m*m + m//2
        for t in range(y - m//4, y + m//4 + 1):
            check(strip(t) >= m)
            count += 1
        for t in range(m*m - m//2, m*m + m//2 + 1):
            check(t == m*m or strip(t) >= m)
            count += 1
    print("arithmetic gap tests", count)


def multiplicities():
    """Verify the exact first and second fringe factorial moments."""
    load = lambda name: run_path(str(Path(__file__).with_name(name)))
    api = load("rooted_orbits.py")
    aut, norm, order = (api[k] for k in ("automorphisms", "normalize", "order"))
    rooted = [norm(t) for t in load("rooted.py")["trees"](11)]
    tested = 0
    for b in (2, 4):
        branch = ()
        for d in range(3):
            p = norm((branch,) + ((),) * (b - 1))
            branch = (branch,)
            s = order(p)
            check(aut(p) * (b if d else 1) == factorial(b))

            def hits(t):
                return int(t == p) + sum(hits(u) for u in t)

            for n in range(s + 1, 12):
                pairs = [(hits(t), factorial(n) // aut(t)) for t in rooted if order(t) == n]
                for r in (1, 2):
                    if n <= r * s:
                        continue
                    count = sum((k if r == 1 else k * (k - 1)) * mass
                                for k, mass in pairs)
                    left = n - r*s
                    exact = Fraction(factorial(n), factorial(left) * aut(p)**r)
                    check(count == exact * left ** (left - 1 + r))
                    tested += 1
    print("fringe moment tests", tested)


if __name__ == "__main__":
    arithmetic()
    multiplicities()
