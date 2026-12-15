"""Rational checks and direct small-tree tests for forest.md."""
from fractions import Fraction as F
from itertools import product
from math import ceil, comb, log

t, u, x, lam = F(709, 1000), F(906, 1000), F(9384, 10000), F(5459, 5000)


def z(d):
    return t + sum(t**i for i in range(2, d+1, 2))


D = z(4)-1
P = u*D/(1+u*D)


def cost(d):
    if d < 2:
        return F(1)
    if d < 6:
        return 1+u*(z(d)-1)
    return z(d)


def total(c, k):
    return sum(comb(k, j)*P**j*(1-P)**(k-j)*cost(c-j)/u**j
               for j in range(min(c, k)+1))


def check_constants():
    assert 0 < z(2)-1 < D < t
    assert t*(1-x) >= (1-u)*D
    assert lam*x > 1
    assert t*x+(t*x)**2/(1-(t*x)**2) < (lam*x)**16
    for c in range(1, 5):
        assert max(1, z(c))**2 < lam**(3*c)
    assert (t+t*t/(1-t*t))**2 < lam**15
    peaks, count = [], 0
    for c in range(1, 16):
        cap = ceil(c/P)
        value, peak = max((total(c, k), k) for k in range(cap+1))
        assert value < lam**c
        peaks.append(peak)
        count += cap+1
    assert peaks == [1, 0, 3, 0, 7, 9, 12, 14, 17, 20, 23, 26, 29, 32, 35]
    # A star with 53 leaves of capacity four attains P at every child.
    # The discounted accounting alone would overspend for capacity 21.
    assert total(21, 53) > lam**21
    # Here even the actual weight with the exact leaf costs overspends.
    assert total(21, 53)*cost(4)**53 < lam**(21+4*53)
    assert total(24, 63)*cost(4)**63 > lam**(24+4*63)
    print(count, "binomial comparisons. Rejected estimate at (21, 53)"
          " and actual unswitched cost at (24, 63).")
    print("Coefficient (decimal display only)", log(lam)-log(t)/2)


def local(d, second, large):
    # A term is (chain, weight, mark).
    b = t*x if large else t
    terms = []
    for j in [1]+list(range(2, d+1, 2)):
        if j > d:
            continue
        a = j+1
        chain = [0]
        while a <= d+1:
            chain.append(a-1)
            a *= 2
        weight = b**j
        if j == 1 and 2 <= d <= 5 and not large:
            if second:
                weight *= x
            else:
                delta = z(d)-1
                terms.append((chain[1:], delta, 1))
                weight -= delta
        terms.append((chain, weight, 0))
    pad = 1-sum((w for _, w, m in terms if not m), F(0))
    if pad > 0:
        terms.append(([0], pad, 0))
    return terms


def build(caps, parents, i, second):
    large = caps[i] >= 16
    children = [j for j, p in enumerate(parents) if p == i]
    terms = []
    for inputs in product(*(build(caps, parents, j, large) for j in children)):
        d = caps[i]-sum(m for _, _, m in inputs)
        if d < 0:
            continue
        chains = {}
        weight = x**(-caps[i]) if large else F(1)
        for child, w, _ in inputs:
            chains.update(child)
            weight *= w
        for chain, w, mark in local(d, second, large):
            terms.append(({**chains, i: chain}, weight*w, mark))
    return terms


def test(caps, parents):
    count = 0
    for second in (False, True):
        terms = build(caps, parents, 0, second)
        values = {}
        U = V = F(0)
        for chains, w, m in terms:
            assert w > 0
            if m:
                assert not second and all(j % 2 for j in chains[0])
                V += w
            else:
                U += w
            for chain in chains.values():
                assert all((b+1) % (a+1) == 0 for a, b in zip(chain, chain[1:]))
            for e in product(*(chains[j] for j in range(len(caps)))):
                values[e] = values.get(e, F(0))+w
        assert U+u*V <= lam**sum(caps) and V <= D*U
        for e in product(*(range(c+1) for c in caps)):
            used = list(e)
            for j, p in enumerate(parents):
                if j:
                    used[p] += e[j] % 2
            if any(a > b for a, b in zip(used, caps)):
                continue
            assert values[e] >= t**sum(e)*(x if second and e[0] % 2 else 1)
            count += 1
    return count


if __name__ == "__main__":
    check_constants()
    cases = [((a, b, c), (-1, 0, r)) for a in (1, 2, 4, 6, 15, 16)
             for b in (2, 4, 16) for c in (1, 4, 6) for r in (0, 1)]
    cases.append(((3, 4, 2, 4, 4), (-1, 0, 0, 1, 1)))
    print(len(cases), "trees,", sum(test(*case) for case in cases),
          "direct coverage tests.")
