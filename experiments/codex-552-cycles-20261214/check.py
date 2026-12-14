"""Run with python3 -B check.py. Exact arithmetic only, standard library, no files written."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, isqrt

if not __debug__:
    raise SystemExit("Run without -O so that assertions are enabled.")


def check_simple_c4free(g):
    assert all(v not in g[v] and all(v in g[u] for u in g[v]) for v in g)
    assert all(len(g[v] & g[u]) <= 1 for u, v in combinations(g, 2))


def deficiency(g):
    """Compute D and check commutation, triangle inequality and first two mixed traces."""
    check_simple_c4free(g)
    k, = set(map(len, g.values()))
    n = len(g)
    r = n - 1 - k*(k-1)
    d = {v: {u for u in g if u != v and not g[v] & g[u]} for v in g}
    h = {v: len(g[v] & d[v]) for v in g}
    assert all(len(d[v]) == r and (k-h[v]) % 2 == 0 for v in g)
    for v, u in product(g, repeat=2):
        assert len(g[v] & d[u]) == len(d[v] & g[u])
        if u in g[v] and u not in d[v]:
            assert h[v] + h[u] <= r
    t1 = sum(h.values())
    t2 = sum(len(d[v] & d[u]) for v in g for u in g[v])
    assert t2 == sum(len(g[u] & d[v]) for v in g for u in d[v])
    return r, Counter(h.values()), t1, t2


def small_graphs():
    # Petersen is an actual failure of the even-q statement if q=2 is allowed.
    pairs = list(map(frozenset, combinations(range(5), 2)))
    petersen = {v: {u for u in pairs if not v & u} for v in pairs}
    assert deficiency(petersen) == (3, {3: 10}, 30, 0)
    assert max(9-len(s) for s in petersen.values()) == 6  # no blue K_1,7
    # Generalized Petersen G(6,2), a small mixed h=1,3 example with r=5.
    g = {(a,i): {(a,(i+d) % 6) for d in (a+1, -a-1)} | {(1-a,i)}
         for a in range(2) for i in range(6)}
    r, h, t1, t2 = deficiency(g)
    assert r == 5 and h == {1: 6, 3: 6} and t1 == 12 + 2*h[3]
    assert t2 == 8*12 - 6*h[3] == 60
    # Check every simple graph on four vertices for the improved second trace.
    edges = list(combinations(range(4), 2))
    admissible = []
    for flags in product((False, True), repeat=len(edges)):
        a = [set() for _ in range(4)]
        for yes, (i,j) in zip(flags, edges):
            if yes:
                a[i].add(j)
                a[j].add(i)
        if all(len(a[i] & a[j]) <= 1 for i,j in edges):
            admissible.append(sum(flags))
    assert max(admissible) == 4
    # Over all rows of a C4-free 5 by 5 binary matrix there are <=10 column pairs.
    assert sum(comb(d,2) for d in (3,3,3,2,2)) == 11
    profiles = (row for row in product(range(6), repeat=5)
                if sum(comb(d,2) for d in row) <= 10)
    assert max(map(sum, profiles)) == 12
    print(f"Petersen q=2 counterexample verified. G(6,2) traces {t1}, {t2}. "
          f"Maximum C4-free edges on four vertices = {max(admissible)}.")


def polarity(p, polynomial):
    """Represent F_(2^d) by binary polynomials modulo the supplied monic polynomial."""
    def multiply(a, b):
        result = 0
        while b:
            if b & 1:
                result ^= a
            a <<= 1
            if a & p:
                a ^= polynomial
            b >>= 1
        return result
    table = [[multiply(a,b) for b in range(p)] for a in range(p)]
    assert all(set(row) == set(range(p)) for row in table[1:])
    # Normalize first nonzero coordinate to 1.
    points = ([(1,a,b) for a,b in product(range(p), repeat=2)]
              + [(0,1,a) for a in range(p)] + [(0,0,1)])
    def orthogonal(x, y):
        return (table[x[0]][y[0]] ^ table[x[1]][y[1]] ^ table[x[2]][y[2]]) == 0
    lines = {x: {y for y in points if orthogonal(x,y)} for x in points}
    assert len(lines) == p*p+p+1 and all(len(line) == p+1 for line in lines.values())
    assert all(len(lines[x] & lines[y]) == 1 for x,y in combinations(points,2))
    absolute = {x for x in points if x in lines[x]}
    nucleus = (1,1,1)
    assert absolute == lines[nucleus] == {x for x in points if x[0]^x[1]^x[2] == 0}
    g = {v: lines[v]-{v} for v in points}
    check_simple_c4free(g)
    assert all(not g[v] & absolute for v in absolute)
    assert all(len(g[v] & absolute) == 1 for v in set(points) - absolute - {nucleus})

    # Remove all absolute points and the nucleus. D is a union of cliques,
    # no AD^i trace contributes, and the signed inertia is exactly -p.
    core = set(points) - absolute - {nucleus}
    r, h, t1, t2 = deficiency({v:g[v] & core for v in core})
    assert (r,h,t1,t2) == (p-2, {0:p*p-1}, 0, 0)
    for v in core:
        assert {w for w in core if w != v and not (g[v] & g[w] & core)} == \
               {w for w in core if w != v and g[v] & g[w] & absolute}

    # Run both deletions for *every* allowed subset and remaining center, r=0..4.
    counts = Counter()
    for v in absolute:
        for r in range(5):
            for others in combinations(absolute-{v}, r):
                first = set(points) - (absolute - {v} - set(others))
                assert len(first) == p*p+r+1 and g[v] <= first and nucleus in g[v]
                final = first - {v} - g[v]
                assert len(final) == p*p-p+r
                delta = min(len(g[u] & final) for u in final)
                assert delta == p-1
                assert len(final)-1-delta == (p-1)**2+r-1
                if r == 3 and p >= 8:
                    # Negative control. Retaining the nucleus gives it just r red neighbors.
                    assert len(g[nucleus] & final) == 3 < p-1
                counts[r] += 1
    assert all(counts[r] == (p+1)*comb(p,r) for r in range(5))
    print(f"F_{p}: {len(points)} points, {len(absolute)} absolute. "
          f"Deletion cases r=0..4: {list(counts.values())}. "
          f"r=3: order {p*p-p+3}, min degree {p-1}, max blue {(p-1)**2+2}.")


def constants():
    # Monotone rational envelopes, odd q. Differences after bounding u by z + 1/z
    # give 1+1/z > 0 in the cardinality estimate.
    a = Q(64,63)
    assert Q(9,4)*a**5 < 4  # squared derivative bound
    assert 1+Q(2,8)+Q(2,64) == Q(41,32)
    assert a**3*(Q(9,4)+Q(135,960)) < Q(13,5)
    assert Q(41,32) + Q(13,5) - 2 < 2
    assert Q(16,64-4) < 1
    assert Q(9,4)*Q(36,35)**5 < 4
    assert Q(36,35)**3*(Q(9,4)+Q(135,512)) < 3
    assert Q(16,36-4) < 1

    # +5: x=1/q, y=1/sqrt(q), largest allowed x,y for each increasing envelope.
    y = Q(1,16)
    x = y*y
    assert y + 2*x < Q(3,2)
    assert -Q(1,2) + Q(75,8)*(1+x)/(1-5*x) < 10
    assert 9+Q(625,16)*(1+2*x)/(1-5*x) < 50
    assert 76*x + 240*x**2 + 400*x**3 < 2
    assert Q(7,2)+3*y+50*x < 4

    # Optional improvement, q>=64. See the polynomials in audit.md.
    y = Q(1,8)
    x = y*y
    assert -Q(1,2) + Q(75,8)*(1+x)/(1-5*x) < 10
    assert 76*x + 240*x**2 + 400*x**3 < 2
    assert 4*y+17*y*y+15*y**3 < Q(3,2)
    B = 1+x+6*x*x
    residual = 3+18*x + Q(75,4)*B/(1-5*x) - Q(71,8) - Q(9,2)
    assert residual < 11 < Q(7,4)*8
    print(f"Rational bounds pass. Improved +5 cubic coefficient <= {residual} < 11.")


def bands():
    # Test exclusion of -m (odd m>0) via positive quantities squared.
    # Each pair is (left obstruction, right obstruction). Either nonnegative excludes -m.
    def odd(p,m):
        return m*m-(p+5), (p-2)**2-(m+1)**2*p
    def plus(q,m):
        return 4*m*m-(q+14), (q-8)**2-4*(m+1)**2*q
    def improved(q,m):
        return 4*m*m-(q+14), (q-4)**2-4*(m+1)**2*q
    for j in list(range(2,10001))+[10**50]:
        for test,scale,lo,hi,count,first in [
                (odd,2,4,5,2*j-3,3), (plus,4,16,14,8*j-12,4), (improved,4,8,14,8*j-8,2)]:
            if j < first:
                continue
            start, end = (scale*j)**2+lo, (scale*j+scale//2)**2-hi
            assert (end-start)//2+1 == count and start%2 == end%2 == 0
            block = ((scale*(j+1))**2-(scale*j)**2)//2
            assert block//2-count == {odd:4, plus:16, improved:12}[test]
            assert test(start, 2*j-1)[1] > 0 and test(end, 2*j+1)[0] == 0
            # Both neighboring even parameters admit an odd integer in the reported interval.
            assert max(test(start-2, 2*j-1)) < 0 and max(test(end+2, 2*j+1)) < 0
    assert isqrt(8) == 2 and 8 > 3**2-5  # exceptional even floor outside the band
    qualifying = []
    for t in range(4,1025):
        p = 2**(2*t+1)
        z = isqrt(p)
        if z%2 == 0:
            assert p-z*z >= 4 and (z+1)**2-p >= 9
            qualifying.append(t)
    assert qualifying[0] == 4 and ((512-1)**2+3,512**2-512+4) == (261124,261636)
    print(f"Endpoint and adjacent controls pass from respective first j through 10000 and 10^50. "
          f"Eligible t=4..1024: {len(qualifying)}. First t={qualifying[0]}.")


if __name__ == "__main__":
    constants()
    bands()
    small_graphs()
    for size, mod in [(4,0b111), (8,0b1011), (16,0b10011)]:
        polarity(size,mod)
