"""Exact controls for covariance.md. Python 3.9+ with the standard library."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import comb, isqrt
from typing import NamedTuple, Optional


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def numerators(adj, lam):
    """Brute force. Covariance entries have common denominator Z**2."""
    n = len(adj)
    total = 0
    seen = [[0]*n for _ in adj]
    for mask in range(1 << n):
        nodes = [v for v in range(n) if mask >> v & 1]
        if any(mask >> w & 1 for v in nodes for w in adj[v]):
            continue
        weight = lam**len(nodes)
        total += weight
        for i in nodes:
            for j in nodes:
                seen[i][j] += weight
    return [[total*seen[i][j] - seen[i][i]*seen[j][j] for j in range(n)]
            for i in range(n)]


def metric(adj, lam):
    n = len(adj)
    cov = numerators(adj, lam)

    @lru_cache(None)
    def t(x, parent):
        odds = Q(lam)
        for w in adj[x]:
            if w != parent:
                odds *= 1-t(w, x)
        return odds/(1+odds)

    def walk(x, y, parent, response, corr2):
        require(cov[x][y] == cov[x][x]*response, "path occupancy product")
        require(cov[x][y]**2 == cov[x][x]*cov[y][y]*corr2,
                "squared path correlation")
        for w in adj[y]:
            if w != parent:
                edge = Q(cov[y][w]**2, cov[y][y]*cov[w][w])
                require(0 < edge < 1, "positive edge length")
                walk(x, w, y, -response*t(w, y), corr2*edge)

    triples = reversed_failures = 0
    for x in range(n):
        walk(x, x, -1, 1, 1)
        # By (5) depth from x increases as |Cov(x,y)| decreases.
        order = sorted(range(n), key=lambda y: -abs(cov[x][y]))
        for i, j, v in combinations(order, 3):
            require(abs(cov[i][j]) >= min(abs(cov[v][i]), abs(cov[v][j])),
                    "earlier-neighbor clique at every threshold")
            triples += 1
            reversed_failures += abs(cov[j][v]) < min(abs(cov[i][j]), abs(cov[i][v]))
    t.cache_clear()
    return triples, reversed_failures


def all_small():
    trees = triples = reversals = 0
    for n in range(2, 8):
        for parents in product(*(range(i) for i in range(1, n))):
            adj = [[] for _ in range(n)]
            for j, i in enumerate(parents, 1):
                adj[i].append(j)
                adj[j].append(i)
            trees += 1
            for lam in (2, 128):
                good, bad = metric(adj, lam)
                triples += good
                reversals += bad
    require(reversals > 0, "negative control failed")
    print("PASS", trees, "parent arrays at two activities,", triples,
          "triples,", reversals, "failures for reversed order")


class Node(NamedTuple):
    empty: int
    full: int
    # Smallest product from this node down to a tracked path vertex.
    weakest: Optional[Q]

    @property
    def odds(self):
        return Q(self.full, self.empty)


def blocks(b, length):
    lam = b*(1+b)**2

    def join(*children, arm=False, forbidden=False):
        a, d = 1, 0 if forbidden else lam
        values = [Q(1)] if arm else []
        for child in children:
            a *= child.empty + child.full
            d *= child.empty
            if child.weakest is not None:
                values.append(child.weakest)
        return Node(a, d, Q(d, a+d)*min(values) if values else None)

    edge = join(join())

    def integer(m, forbidden=False):
        z = join(join(), forbidden=forbidden)
        g = join(join(join(join(), join(z))))
        digits = []
        while m > 1:
            digit = 2 if m >= 4 and m % 2 == 0 else 1
            m = m//digit-1
            digits.append(digit)
        for digit in reversed(digits):
            g = join(join(g, edge) if digit == 2 else join(g))
        return g

    def arm(forbidden):
        v = integer(isqrt(lam), forbidden)
        for _ in range(length):
            v = join(v, arm=True)
        return v

    normal, altered = arm(False), arm(True)
    ratio = normal.odds/altered.odds
    require(max(ratio, 1/ratio)*(lam-3) <= lam, "mark perturbation")
    d = Q(lam, b)/(1+normal.odds)-1
    m = isqrt(lam//d)-1

    def options(i):
        other = integer(i)
        side = join(other, other)
        return join(normal, side), join(altered, side)

    # One altered mark per branch. Choose brackets using the unaltered odds.
    low, high = options(m-2), options(m+2)
    tests = 0
    for height in range(4):
        x, y = low[0].odds, high[0].odds
        require(x <= b <= y and y/x <= 1+Q(4, b), "binary bracket")
        for candidate in (low, high):
            for changes in range(3):
                branches = [candidate[int(i < changes)] for i in range(3)]
                center = join(*branches)
                var = Q(center.empty*center.full, (center.empty+center.full)**2)
                response = min(branch.weakest for branch in branches)
                bound = Q(b, b+1)**(height+1)*(1-Q(4, b))
                require(4*var*response**2 >= bound**2, "all tracked arm vertices")
                tests += 1
        if height < 3:
            def merge(a, c):
                return join(a[0], c[0]), join(a[1], c[0])

            big, middle, small = merge(low, low), merge(low, high), merge(high, high)
            low, high = (small, middle) if middle[0].odds >= b else (middle, big)
            require(high[0].odds/low[0].odds <= y/x, "bracket contraction")
    return tests


def paths():
    count = 0
    for m in range(1, 9):
        sizes = [0]*(m+1)
        maxima = []
        for mask in range(1 << (2*m)):
            if mask & (mask >> 1):
                continue
            size = bin(mask).count("1")
            sizes[size] += 1
            if size == m:
                maxima.append((mask & 1, mask >> (2*m-1)))
        require(maxima.count((1, 1)) == m-1 and maxima.count((1, 0)) == 1 and
                maxima.count((0, 1)) == 1, "endpoints of maxima")
        for j in range(m+1):
            require(sizes[m-j] == comb(m+j+1, 2*j+1), "smaller paths")
            count += 1
    return count


if __name__ == "__main__":
    all_small()
    checks = sum(blocks(b, m*isqrt(b)) for b in (64, 100, 256, 400) for m in (1, 2))
    print("PASS", checks, "branch choices and", paths(), "path ranks")
