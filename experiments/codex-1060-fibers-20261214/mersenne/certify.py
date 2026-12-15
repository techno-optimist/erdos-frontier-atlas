"""Exact inversion of h(k) = k sigma(k) in multiplicative coordinates."""
from collections import Counter
from functools import cache
from math import isqrt, prod


def require(ok, reason="failed coordinate inversion"):
    if not ok:
        raise ValueError(reason)


@cache
def prime(p):
    return p >= 2 and all(p % i for i in range(2, isqrt(p)+1))


@cache
def peel(p):
    """Coordinates of p in the basis 2 and t(t+1) for odd primes t."""
    if p == 2:
        return {2: 1}
    z = Counter({p: 1})
    v = p+1
    q = 2
    while q*q <= v:
        while v % q == 0:
            z.subtract(peel(q))
            v //= q
        q += 1 if q == 2 else 2
    if v > 1:
        z.subtract(peel(v))
    return {u: t for u, t in z.items() if t}


def solve(factors, odd):
    """Enumerate the complete fiber, deferring binary squarefree choices."""
    n = prod(p**e for p, e in factors)
    require(len(factors) == len(dict(factors)) and
            all(prime(p) and e >= 1 for p, e in factors), "bad factorization")

    def coord(x):
        c = Counter()
        for p, _ in factors:
            while x % p == 0:
                c.update(peel(p))
                x //= p
        require(x == 1)
        return {u: d for u, d in c.items() if d}

    target = coord(n)
    active, unit = {}, []
    for p, e in factors:
        if odd and p == 2:
            continue
        row = {0: {}}
        for d in range(1, e+1):
            x = p**d
            h = x*((x*p-1)//(p-1))
            if n % h == 0:
                row[d] = coord(h)
        if len(row) > 1:
            if p > 2 and max(row) == 1:
                unit.append(p)
            else:
                active[p] = row

    support = set(target) | set(unit)
    for row in active.values():
        for vector in row.values():
            support.update(vector)
    ps = sorted(support)
    ix = {p: i for i, p in enumerate(ps)}
    lb = [target.get(p, 0) - (p in unit) for p in ps]
    ub = [target.get(p, 0) for p in ps]
    # For each prefix, bound its sum by the target intervals minus the
    # independent extrema of the remaining rows. Every row includes zero.
    bases = sorted(active, key=lambda p: p if p > 2 else 16, reverse=True)
    low, high = lb.copy(), ub.copy()
    additions = []
    for p in reversed(bases):
        row = active[p]
        test = []
        indices = {ix[q] for vector in row.values() for q in vector}
        order = sorted(indices, key=lambda j: high[j]-low[j])
        for e, vector in row.items():
            # Include zeroes. The allowed interval can shrink at this step
            # even if the selected power does not change this coordinate.
            test.append((p**e, [(j, vector.get(ps[j], 0)) for j in order]))
        additions.append((low.copy(), high.copy(), test))
        for j in indices:
            values = [vector.get(ps[j], 0) for vector in row.values()]
            low[j] -= max(values)
            high[j] -= min(values)
    additions.reverse()
    if any(a > 0 or b < 0 for a, b in zip(low, high)):
        return []

    r = [0]*len(ps)
    results = []

    def rec(i, x):
        if i == len(additions):
            require(all(a <= v <= b for a, v, b in zip(lb, r, ub)))
            results.append(x*prod(p for p in unit if r[ix[p]] < ub[ix[p]]))
            return
        lo, hi, choices = additions[i]
        for t, changes in choices:
            for j, d in changes:
                if not lo[j] <= r[j]+d <= hi[j]:
                    break
            else:
                for j, d in changes:
                    r[j] += d
                rec(i+1, x*t)
                for j, d in changes:
                    r[j] -= d
    rec(0, 1)
    require(len(set(results)) == len(results))
    for x in results:
        require(x % 2 or not odd)
        y, h = x, x
        for p, _ in factors:
            s = 1
            while y % p == 0:
                s *= p
                y //= p
            h *= (s*p-1)//(p-1)
        require(y == 1 and h == n)
    return sorted(results)


def run(row):
    factors = row["factors_of_C"]
    require(factors[0][0] == 2)
    a = solve(factors, False)
    require(len(a) == row["f"], "wrong total count")
    twice = [[2, factors[0][1]+1]] + factors[1:]
    b = solve(twice, True)
    require(len(b) == row["g"], "wrong odd count")
    return a, b
