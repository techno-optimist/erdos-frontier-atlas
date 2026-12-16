"""Exact finite controls for rooted-deletions.md. Python 3.9+."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import factorial, prod
from pathlib import Path
from runpy import run_path


def check(ok):
    if not ok:
        raise ArithmeticError("pruning calculation failed")


def load(name):
    return run_path(str(Path(__file__).with_name(name)))


api = load("rooted_orbits.py")
normalize, aut = api["normalize"], api["automorphisms"]


def chain(n):
    s = ()
    for _ in range(n - 1):
        s = (s,)
    return s


@lru_cache(None)
def deleted(t, d):
    """Literal downward path deletions and root-preserving orbit sizes."""
    adj = api["graph"](t)
    upper = {v: {w for w in adj[v] if w > v} for v in adj}
    parent = {w: v for v in upper for w in upper[v]}

    def marked(v, p, skip):
        return (v == p, tuple(sorted(marked(w, p, skip) for w in upper[v]
                                     if w != skip)))

    output = set()
    for tip in adj:
        if upper[tip]:
            continue
        x = tip
        removed = {x}
        for _ in range(d - 1):
            if x == 0 or len(upper[parent[x]]) != 1:
                break
            x = parent[x]
            removed.add(x)
        else:
            if x != 0:
                p = parent[x]
                remaining = {v: adj[v] - removed for v in adj if v not in removed}
                u = api["shape"](remaining, 0)
                key = marked(0, p, x)
                q = sum(marked(0, v, x) == key for v in remaining)
                output.add((u, q))
    return frozenset(output)


def direct(t, d):
    return max((q for _, q in deleted(t, d)), default=0)


def maximum_by_constraints(t, d):
    result = int(chain(d) in t)
    counts = Counter(t)
    for v in counts:
        for u, q in deleted(v, d):
            result = max(result, q * (1 + counts[u]))
    return result


def enumeration(shapes):
    checks = 0
    for t in shapes:
        for d in range(1, 4):
            check(maximum_by_constraints(t, d) == direct(t, d))
            checks += 1
    print("root recursions", checks)


def balanced():
    factorizations = load("rooted_scales.py")["factors"]
    count = 0
    for t in range(2, 81):
        for parts in factorizations(t):
            q, b = prod(parts[1:]), parts[0]
            for d in (1, 2, 3):
                u, v = (), chain(1 + d)
                for k in reversed(parts[1:]):
                    v = normalize((v,) + (u,) * (k - 1))
                    u = (u,) * k
                check(aut(v) * q == aut(u))
                # Verify I(U,O)^{-1}, with powers of e omitted.
                work = 1
                for i, k in enumerate(parts):
                    work *= factorial(k)**prod(parts[:i])
                check(aut(u)**b * factorial(b) == work)
                count += 1
    print("full level tests", count)


def expansion(shapes, d, h):
    """Finite subset expansion in unlabelled sampling at z=1/3."""
    vertices = [s for s in shapes if api["order"](s) <= 4 and direct(s, d) < h]
    edges = [(i, j, (h-1)//q) for j, v in enumerate(vertices)
             for u, q in deleted(v, d)
             for i, t in enumerate(vertices) if t == u]
    cap = h - 1
    laws = []
    for s in vertices:
        w = Fraction(1, 3)**api["order"](s)
        # Counts at least cap can all be replaced by cap.
        laws.append([(1 - w)*w**i for i in range(cap)] + [w**cap])
    total = Fraction(0)
    signed = Counter()
    for counts in product(range(cap + 1), repeat=len(vertices)):
        if any(counts[i] >= a and counts[j] > 0 for i, j, a in edges):
            continue
        total += prod(law[k] for law, k in zip(laws, counts))
        options = [((1, law[k]),) if k else ((1, law[0]-1), (0, 1))
                   for law, k in zip(laws, counts)]
        for terms in product(*options):
            support = frozenset(i for i, (flag, _) in enumerate(terms) if flag)
            signed[support] += prod(w for _, w in terms)
    check(0 < total < 1)
    check(sum(signed.values()) == total and signed[frozenset()] == 1)
    for support, value in signed.items():
        if value:
            endpoints = {v for i, j, a in edges if i in support and j in support
                         for v in (i, j)}
            check(endpoints == support)
    print("subset expansion", d, h, len(vertices), "types", total)


def main():
    shapes = [normalize(t) for t in load("rooted.py")["trees"](11)]
    enumeration(shapes)
    balanced()
    for d in (1, 2):
        expansion(shapes, d, 3)


if __name__ == "__main__":
    main()
