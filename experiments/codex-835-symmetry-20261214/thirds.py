"""Classify the orientations of 5-subsets of 10 forced by order three.
Python >=3.9. Exact arithmetic only. See odd.md for the reductions."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import comb

I = range(4)
B = range(6)  # labels 4,...,9 in the full orientation
PAIRS = list(combinations(I, 2))
EDGES = list(combinations(B, 2))
TRIPLES = list(combinations(B, 3))
ALL = list(map(frozenset, combinations(range(10), 5)))
UNIVERSE = frozenset(range(10))


def check(condition):
    if not condition:
        raise ValueError("failed consistency check")


def shape(graph):
    triangle = any(all(graph[EDGES.index(e)] for e in combinations(x, 2))
                   for x in TRIPLES)
    return sum(graph), triangle


def graphs():
    for graph in product(range(2), repeat=len(EDGES)):
        if all(sum(v for e, v in zip(EDGES, graph) if x in e) in (2, 5)
               for x in B):
            yield graph


def quadruples(options):
    for h, a in enumerate(options):
        if h and shape(a) == shape(options[h-1]):
            continue
        for b, c, d in combinations_with_replacement(options[h:], 3):
            if len({sum(row) % 3 for row in zip(a, b, c, d)}) == 1:
                yield a, b, c, d


@lru_cache(None)
def candidates(a, b):
    """Solve all pair-sum equations over F3, retaining binary solutions."""
    rows = [[int(set(e) <= set(x)) for x in TRIPLES] + [(-u-v) % 3]
            for e, u, v in zip(EDGES, a, b)]
    pivots = []
    for col in range(20):
        h = len(pivots)
        pivot = next((j for j in range(h, len(rows)) if rows[j][col]), None)
        if pivot is None:
            continue
        rows[pivot], rows[h] = rows[h], rows[pivot]
        rows[h] = [u*rows[h][col] % 3 for u in rows[h]]
        for j, row in enumerate(rows):
            if j != h:
                rows[j] = [(u-row[col]*v) % 3 for u, v in zip(row, rows[h])]
        pivots.append(col)
    if any(row[-1] for row in rows[len(pivots):]):
        return set()
    free = [j for j in range(20) if j not in pivots]
    out = set()
    for bits in product(range(2), repeat=len(free)):
        y = [0]*20
        for j, bit in zip(free, bits):
            y[j] = bit
        for col, row in zip(pivots, rows):
            y[col] = (row[-1] - sum(row[j]*y[j] for j in free)) % 3
            if y[col] == 2:
                break
        else:
            out.add(tuple(y))
    return out


def opposite(y):
    # Complementation reverses lexicographic order on 3-subsets of 6.
    return tuple(1-bit for bit in reversed(y))


def assignments(A):
    by_pair = []
    for i in (1, 2, 3):
        j, k = (t for t in (1, 2, 3) if t != i)
        by_pair.append([s for s in candidates(A[j], A[k])
                        if opposite(s) in candidates(A[0], A[i])])
    for bits in product(*by_pair):
        Y = {}
        for i, y in enumerate(bits, 1):
            Y[0, i] = y
            Y[tuple(t for t in (1, 2, 3) if t != i)] = opposite(y)
        yield Y


def build(A, Y):
    H = set()
    for t in ALL:
        p = tuple(i for i in I if i in t)
        x = tuple(i for i in B if i+4 in t)
        if len(p) == 4:
            value = 1
        elif len(p) == 3:
            i = next(i for i in I if i not in p)
            value = A[i][EDGES.index(x)]
        elif len(p) == 2:
            value = Y[p][TRIPLES.index(x)]
        elif len(p) == 1:
            value = 1-A[p[0]][EDGES.index(tuple(i for i in B if i not in x))]
        else:
            value = 0
        if value:
            H.add(t)
    check(all((t in H) != (UNIVERSE-t in H) for t in ALL))
    return H


def classify(H, regular):
    def stars(j):
        return Counter(frozenset(u) for t in H for u in combinations(t, j))
    counts = stars(4)
    if any(n % 3 for n in counts.values()):
        return None
    for j in range(4):
        freq = stars(j)
        check(all((2*freq[frozenset(u)]-comb(10-j, 5)) % 3 == 0
                  for u in combinations(range(10), j)))
    D = {i for i in range(10) if stars(1)[frozenset({i})] == 81}
    if D:
        check(len(D) == 5 and H == {t for t in ALL if len(t & D) >= 3})
        return "majority"
    check(set(stars(2).values()) == {28} and len(stars(2)) == 45)
    check(Counter(counts.values()) == {6: 15, 3: 180})
    extreme = [u for u in map(frozenset, combinations(range(10), 4))
               if counts[u] in (0, 6)]
    check(len(set(frozenset(t) for u in extreme for t in combinations(u, 3)))
          == 120)
    perm = [0, 1, 2, 3, 7, 8, 9, 4, 5, 6]
    if not regular:
        regular.update(H)
    check(H == regular or {frozenset(perm[i] for i in t) for t in H} == regular)
    return "regular"


def replay():
    options = sorted(graphs(), key=shape)
    counts = Counter()
    regular = set()
    n = m = 0
    for A in quadruples(options):
        n += 1
        for Y in assignments(A):
            m += 1
            kind = classify(build(A, Y), regular)
            if kind is not None:
                counts[kind] += 1
    print("graphs", len(options), "quadruples", n, "assignments", m)
    print("normalized survivors", dict(counts))
    check((len(options), n, m) == (86, 9, 219))
    check(counts == {"regular": 2, "majority": 7})


if __name__ == "__main__":
    replay()
