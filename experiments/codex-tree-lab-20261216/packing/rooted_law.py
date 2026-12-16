"""Controls for rooted-law.md. Uses the adjacent rooted tree scripts."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import factorial, prod
from pathlib import Path
from runpy import run_path


def check(ok):
    if not ok:
        raise ArithmeticError("multiplicity calculation failed")


def load(name):
    return run_path(str(Path(__file__).with_name(name)))


@lru_cache(None)
def multiplicity(t):
    return max([1] + [k * multiplicity(v) for v, k in Counter(t).items()])


@lru_cache(None)
def orders(t):
    return factorial(len(t)) * prod(orders(c) for c in t)


def product_test(shapes, api, ordered, labeled):
    """Compare the child-shape product with direct equivalence classes."""
    order = api["order"]
    denominator = orders if ordered else api["automorphisms"]
    if not labeled:
        denominator = lambda t: 1
    data = [(order(t), denominator(t), multiplicity(t)) for t in shapes]
    maximum = max(s for s, _, _ in data)
    tests = 0
    for h in range(2, maximum + 1):
        expected = [F(0)] * maximum
        factors = Counter()
        for s, a, m in data:
            if m < h:
                expected[s-1] += F(1, a)
                factors[s, a, (h-1) // m] += 1
        accum = [F(1)] + [F(0)] * (maximum - 1)
        for (s, a, allowed), count in factors.items():
            for _ in range(count):
                for i in range(maximum - 1, s - 1, -1):
                    for b in range(1, min(allowed, i // s) + 1):
                        denom = a**b * (factorial(b) if labeled else 1)
                        accum[i] += accum[i - b*s] / denom
        check(accum == expected)
        tests += maximum
    return tests


def signature(adj, root, marked, distinguish=None):
    """Canonical rooted shape with one subset and one vertex colored."""
    def walk(v, parent):
        return (v in marked, v == distinguish, tuple(sorted(
            walk(w, v) for w in adj[v] if w != parent)))
    return walk(root, None)


def marked_sets(adj):
    found = set()
    n = len(adj)
    children = [set(w for w in adj[i] if w > i) for i in range(n)]
    options = [i for i in range(n) if all(children[w] for w in children[i])]
    for index in range(1, 1 << len(options)):
        marked = {v for j, v in enumerate(options) if index >> j & 1}
        if len({signature(adj, 0, marked, v) for v in marked}) == 1:
            found.add((len(marked), signature(adj, 0, marked)))
    return Counter(r for r, _ in found)


def bias(rooted, api, maximum):
    """Count vertex and ordered-pair orbits on each free shape."""
    free = set()
    total, pairs, rooted_by_size = Counter(), Counter(), Counter()
    counted = Counter()
    for t in rooted:
        adj = api["graph"](t)
        n = len(adj)
        key = min(api["shape"](adj, v) for v in adj)
        rooted_by_size[n] += 1
        if key in free:
            continue
        free.add(key)
        a = len({signature(adj, v, ()) for v in adj})
        b = len({signature(adj, v, (), w) for v in adj for w in adj})
        check(a*a <= b)
        total[n] += a
        pairs[n] += b
        counted[n] += 1
    check(total == rooted_by_size)
    for n in range(1, maximum + 1):
        check(pairs[n] == total[n] + sum(total[j] * pairs[n-j]
                                         for j in range(1, n)))
        check(2 * counted[n] == 2 * total[n] + (total[n//2] if n % 2 == 0 else 0)
              - sum(total[j]*total[n-j] for j in range(1, n)))
    return len(free)


def polya(limit):
    """[z^n]Y and [z^n]B via the rooted multiset recursion."""
    y = [0, 1]
    extra = [F(0), F(0)]
    for n in range(2, limit + 1):
        k = n - 1
        top = sum(y[n-j] * j * (y[j] + extra[j]) for j in range(1, n))
        check(top % k == 0)
        y.append(int(top // k))
        extra.append(F(sum(d*y[d] for d in range(1, n) if n % d == 0), n))
    return y, extra


def coefficients(y, maximum):
    """c[s,r] via the unique common marked child type."""
    c = Counter()
    for s in range(1, maximum + 1):
        c[s, 1] = y[s] - y[s - 1]  # mark just the root
        for m in range(1, s):
            # m copies of one marked descendant shape.
            for t in range(1, (s-1) // m + 1):
                for r in range(1, t + 1):
                    c[s, m*r] += y[s - m*t] * c[t, r]
    return c


def direct(c, y):
    api = load("rooted_orbits.py")
    plane = load("rooted_plane.py")
    rooted = [api["normalize"](t) for t in load("rooted.py")["trees"](11)]
    ordered = [t for n in range(1, 10) for t in plane["trees"](n)]
    for t in ordered:
        x, _ = plane["direct"](t)
        check(multiplicity(t) == x[1] and multiplicity(api["normalize"](t)) == x[2])
    tests = product_test(ordered, api, True, True)
    tests += product_test(rooted, api, False, True)
    tests += product_test(rooted, api, False, False)
    print("product coefficients", tests, "free shapes", bias(rooted, api, 11))
    marked, frequencies = Counter(), Counter()
    for t in rooted:
        n = api["order"](t)
        q = multiplicity(t)
        frequencies[n - q, q] += 1
        if n <= 8:
            for r, count in marked_sets(api["graph"](t)).items():
                marked[n, r] += count
    for s in range(1, 9):
        for r in range(1, s + 1):
            check(marked[s, r] == c[s, r])
        for q in range(s*s+1, 12-s):
            check(frequencies[s, q] == sum(c[s, r] for r in range(1, s+1) if q % r == 0))
    check(Counter(api["order"](t) for t in rooted) == Counter(dict(enumerate(y[1:12], 1))))
    print("marked shapes through 8", sum(marked.values()))


def bound_power_series(x, extra):
    """Enclose x exp(1+B(x)) and 1+x B'(x)."""
    n = len(extra) - 1
    # j [z^j]B <= j 2^j from tree counts <= 4^(s-1).
    q = 2*x
    tail = q**(n + 1) * (n + 1 - n*q) / (1 - q)**2
    B = sum(b * x**i for i, b in enumerate(extra))
    tau = 1 + sum(i*b * x**i for i, b in enumerate(extra))
    unit = 10**30
    low = 1 + F(B*unit // 1, unit)
    high = 1 + F((B + tail)*unit // 1 + 1, unit)
    check(low < high < 2)
    lo = sum(low**i / factorial(i) for i in range(41))
    # From the first omitted term onward the ratio is at most 2/42.
    hi = sum(high**i / factorial(i) for i in range(41)) + 2*high**41/factorial(41)
    return (x*lo, x*hi), (tau, tau + tail)


def envelope(c, S, K, x, upper):
    """Scaled integer arithmetic for the two extremal sums in (4)."""
    unit = 10**80
    a = [unit]
    for _ in range(2*K*S):
        a.append(a[-1] * x.numerator // x.denominator + int(upper))
    minimum = maximum = unit
    for s in range(1, S + 1):
        for r in range(1, s + 1):
            if not c[s, r]:
                continue
            for k in range(2, K + 1):
                denominator = unit - a[k*r]
                maximum += unit*c[s, r]*a[k*s] // denominator + int(upper)
                minimum += unit*c[s, r]*a[k*(s+r)-1] // denominator + int(upper)
    tail = F(0)
    if upper:
        tail = ((2*x)**(S + 1) / (1 - 2*x) + 2*x**K / (1 - 2*x**K))
        tail /= (1 - x*x) * (1 - x)
    return F(minimum, unit) + tail, F(maximum, unit) + tail


def bracket(name, lo, hi):
    q = 10**9
    a = lo*q // 1
    b = hi*q // 1 + 1
    check(a <= lo*q < hi*q <= b)
    print(name, a, b, "in units of 10^-9")


def main():
    y, extra = polya(128)
    S, K = 64, 24
    c = coefficients(y, S)
    direct(c, y)
    l = F(33832185689920, 10**14)
    u = F(33832185689921, 10**14)
    fx, tlo = bound_power_series(l, extra)
    fy, thi = bound_power_series(u, extra)
    check(fx[1] < 1 < fy[0])
    a, b = envelope(c, S, K, l, False)
    d, e = envelope(c, S, K, u, True)
    bracket("tau", tlo[0], thi[1])
    bracket("minimum Psi", a, d)
    bracket("maximum Psi", b, e)
    bracket("minimum Psi/tau", a / thi[1], d / tlo[0])
    bracket("maximum Psi/tau", b / thi[1], e / tlo[0])


if __name__ == "__main__":
    main()
