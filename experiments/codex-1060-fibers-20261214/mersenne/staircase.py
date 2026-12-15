"""Exact layer construction. Python 3.9+. No floating-point decisions."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, lcm, prod


@lru_cache(None)
def divisors(n):
    return [j for j in range(1, n+1) if n % j == 0]


@lru_cache(None)
def phi(n):
    return n-sum(phi(j) for j in divisors(n)[:-1])


@lru_cache(None)
def cyclo(q, n):
    value, rem = divmod(q**n-1, prod(cyclo(q, j) for j in divisors(n)[:-1]))
    assert rem == 0
    return value


def diagonal(i):
    return 1 if i == 1 else 4*3**(i-2)-2**(i-2)


def points(m, i):
    return [m*2**a*3**(i-1-a) for a in range(i)]


def layer(q, m, i):
    if not q:
        return phi(m)*diagonal(i)
    return prod(cyclo(q, d) for d in points(m, i))


def optimal(k, q):
    # q=0 asks for degree. The first k numbers coprime to 6 are <=3k.
    # Each yields a layer-one log cost < 3k+2. Any competing
    # slice has layer-one cost <= 3k+2 and hence phi(m) <= 3k+4.
    assert k >= 1 and (q == 0 or q >= 2)
    candidates = []
    for m in range(1, 2*(3*k+4)**2+1, 2):
        if m % 3 == 0 or phi(m) > 3*k+4:
            continue
        i = 1
        while phi(m)*diagonal(i)-2*i <= 3*k+2:
            candidates.append((layer(q, m, i), m, i))
            i += 1
    choices = sorted(candidates)[:k]
    ranks = Counter(m for _, m, _ in choices)
    result = sorted(j for m, i in ranks.items() for j in points(m, i))
    value = (prod if q else sum)(v for v, _, _ in choices)
    return value, result


def direct(B, q):
    if q:
        return lcm(*(q**b-1 for b in B))
    return sum(phi(d) for d in set().union(*(divisors(b) for b in B)))


def primitive(B):
    return all(b % a for i, a in enumerate(B) for b in B[i+1:])


def exhaustive(N, K, bases):
    best = {}
    nodes = 0

    def step(B, remaining):
        nonlocal nodes
        nodes += 1
        if B:
            for q in bases:
                key = len(B), q
                value = direct(B, q)
                if key not in best or value < best[key]:
                    best[key] = value
        if len(B) < K:
            for i, a in enumerate(remaining):
                step(B+[a], [b for b in remaining[i+1:] if b % a])

    step([], list(range(1, N+1)))
    for k in range(1, K+1):
        for q in bases:
            value, B = optimal(k, q)
            assert max(B) <= N and len(B) == k and primitive(B)
            assert value == direct(B, q) == best[k, q]
    return nodes-1


def small_checks():
    for q in (2, 3, 4):
        for i in (1, 2):
            assert layer(q, 1, i) < layer(q, 1, i+1)
        for n, imax in [(5, 3), (7, 2)]:
            for i in range(1, imax+1):
                assert layer(q, 1, i+1) < layer(q, n, i)
    assert optimal(5, 2) == (90531315, [4, 5, 6, 7, 9])
    # If comparability is allowed both minima can drop.
    for q in (0, 2, 7):
        assert direct([1, 2], q) < optimal(2, q)[0]
    # A greedy strategy that insists on keeping the fourth optimum fails.
    _, four = optimal(4, 2)
    assert four == [2, 3, 5, 7]
    assert all(b in four or not primitive(sorted(four+[b])) or
               direct(four+[b], 2) > optimal(5, 2)[0] for b in range(1, 28))
    assert 2**28-1 > optimal(5, 2)[0]


def atan_bounds(q):
    def partial(n):
        return sum(F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(n))
    return partial(14), partial(15)


def constants():
    # Machin's formula and the usual Euler evaluations give
    # H = 30*zeta(3)/pi**4 times the diagonal series.
    a, b = atan_bounds(5)
    c, d = atan_bounds(239)
    pi0, pi1 = 16*a-4*d, 16*b-4*c
    n, scale = 5000, 10**18
    s = F(sum(scale//j**3 for j in range(1, n+1)), scale)
    z0 = s+F(1, 2*(n+1)**2)
    z1 = s+F(n, scale)+F(1, 2*n*n)
    r = 1+sum(F(1, diagonal(j+2)) for j in range(30))
    left = 30*z0*r/pi1**4
    right = 30*z1*(r+F(1, 2*3**30))/pi0**4
    assert F("0.5476937013") < left < right < F("0.5476937014")
    assert F("1.04660756")**2 < 2*left < 2*right < F("1.04660757")**2


if __name__ == "__main__":
    small_checks()
    constants()
    bases = (0, 2, 3, 4, 5, 11)
    nodes = exhaustive(22, 8, bases)
    print("21 comparisons, bounds on H, two invalid variants checked.")
    print(nodes, "nonempty primitive sets on [1,22] through size 8,",
          len(bases), "objectives per set.")
    for k in (5, 10, 20):
        val, bs = optimal(k, 2)
        assert len(bs) == k and primitive(bs) and val == direct(bs, 2)
        print("q=2 k=", k, "bits", val.bit_length(), "exponents", bs)
