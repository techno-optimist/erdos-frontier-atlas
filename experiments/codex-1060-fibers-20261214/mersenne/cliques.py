"""Cross-check the graph, clique reconstruction and exponent restrictions."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import prod, isqrt


@lru_cache(None)
def factors(v):
    d, result = 2, Counter()
    while d*d <= v:
        while v % d == 0:
            result[d] += 1
            v //= d
        d += 1 if d == 2 else 2
    if v > 1:
        result[v] += 1
    return result


@lru_cache(None)
def coords(v):
    answer = factors(v).copy()
    for prime, power in factors(v).items():
        if prime > 2:
            for p, a in coords(prime+1).items():
                answer[p] -= power*a
    return Counter({p: a for p, a in answer.items() if a})


def two(b):
    return 2**(b-1)*(2**b-1)


def mers(b):
    return b > 1 and factors(2**b-1) == {2**b-1: 1}


def graph(limit):
    V = range(1, limit+1)
    C = {b: coords(two(b)) for b in V}
    edges = set()
    for a, b in combinations(V, 2):
        v, w = C[a], C[b]
        if v[2] == w[2] and all(abs(v[p]-w[p]) <= 1 for p in v.keys() | w.keys()):
            assert b % a != 0 and mers(a) == mers(b)
            edges.add((a, b))
    assert all((a, b) in edges for a, b in combinations([b for b in V if mers(b)], 2))
    assert (4, 10) in edges and (9, 10) in edges and (4, 9) not in edges
    found = 0

    def visit(group, allowed):
        nonlocal found
        if len(group) >= 2:
            primes = set().union(*(set(C[a]) for a in group)) - {2}
            top = {p: max(C[a][p] for a in group) for p in primes}
            images = set()
            for a in group:
                odd = [p for p in top if C[a][p] != top[p]]
                images.add(two(a)*prod(p*(p+1) for p in odd))
            assert len(images) == 1
            found += 1
        for a in allowed:
            visit(group+[a], [b for b in allowed if (a, b) in edges])

    visit([], list(V))
    print(len(edges), "edges and", found, "simultaneous reconstructions through", limit)
    return edges


def sieve(bound, edges):
    # From actual k to n, without the change of basis.
    sigma = [0]*(bound+1)
    good = [True]*(bound+1)
    for d in range(1, bound+1):
        for j in range(d, bound+1, d):
            sigma[j] += d
    for d in range(3, isqrt(bound)+1, 2):
        for j in range(d*d, bound+1, d*d):
            good[j] = False
    data = {}
    pairs = 0
    for k in range(1, bound+1):
        if good[k]:
            b = (k & -k).bit_length()
            bucket = data.setdefault(k*sigma[k], [])
            for other in bucket:
                assert tuple(sorted([other, b])) in edges
                pairs += 1
            bucket.append(b)
    print(pairs, "direct pairs through input", bound)
    # Dropping squarefreeness permits repeated shifted exponents.
    assert not good[315] and not good[351] and 315*sigma[315] == 351*sigma[351]


if __name__ == "__main__":
    sieve(40000, graph(42))
