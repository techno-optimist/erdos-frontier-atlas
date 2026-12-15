"""P502 / P503. Boolean polynomial identities and an exact 277-point witness."""
from collections import Counter
from itertools import combinations, product
import json


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


# A polynomial in independent bits is the set of its squarefree monomials.
# Each monomial is a bit mask. Addition is symmetric difference.
ZERO = set()
ONE = {0}


def mul(a, b):
    if not a or not b:
        return set()
    out = set()
    for u in a:
        for v in b:
            w = u | v  # in the Boolean ring each bit is idempotent
            if w in out:
                out.remove(w)
            else:
                out.add(w)
    return out


def add4(x, y):
    a, b = x
    c, d = y
    return a ^ c, b ^ d ^ mul(a, c)


def product4(x, y):
    a, b = x
    c, d = y
    return mul(a, c), mul(b, c) ^ mul(a, d)


def diff4(x, y):
    return add4(x, (y[0], y[0] ^ y[1]))


def universal(n, r, damage=False):
    """All basis residues with this rank, and all residues of two points."""
    counter = iter(range(1, 100000))

    def bit():
        return {1 << next(counter)}

    idx = range(n)
    active = range(r)
    edges = list(combinations(idx, 2))
    pairs = [(i, i+1) for i in range(0, r, 2)]
    a = [(bit(), bit()) for i in idx]
    b = {(i, j): (ONE if i < r and j == (i ^ 1) else ZERO, bit())
         for i, j in edges}
    x = [(bit(), bit()) for i in idx]
    y = [(bit(), bit()) for i in idx]
    z = [diff4(xx, yy) for xx, yy in zip(x, y)]

    def direct(v):
        lo, hi = set(), set()

        def accumulate(pair):
            a, b = pair
            hi.symmetric_difference_update(b)
            hi.symmetric_difference_update(mul(lo, a))
            lo.symmetric_difference_update(a)
        for i in idx:
            accumulate(product4(a[i], product4(v[i], v[i])))
        for i, j in edges:
            accumulate(product4(b[i, j], product4(v[i], v[j])))
        return lo, hi

    def lift(v, q):
        low = [t for t, h in v]
        aux = [v[i][1] ^ mul(q, low[i]) for i in active]
        w = {(i, j): mul(low[i], low[j]) for i, j in combinations(active, 2)}
        return low, aux, w

    def xor(u, v):
        return [i ^ j for i, j in zip(u, v)]

    def evaluate(v, t, w):
        # Separate low-bit correction for the ratio 1:2. Both it and the
        # second-bit form must work on sums of lifts as well as single lifts.
        low, high = set(), set()
        terms = [mul(a[i][0], v[i]) for i in idx] + [w[p] for p in pairs]
        for i in idx:
            low ^= mul(a[i][0], v[i])
            high ^= mul(a[i][1], v[i])
        for edge in pairs:
            vi, vj = [v[i] for i in edge]
            low ^= mul(vi, vj)
            high ^= mul(vi, vj) ^ w[edge]
        for i, j in edges:
            high ^= mul(b[i, j][1], mul(v[i], v[j]))
        for i in active:
            high ^= mul(t[i], v[i ^ 1])
        for h, k in combinations(terms, 2):
            high ^= mul(h, k)
        if not damage:
            for (i, j), (k, l) in combinations(pairs, 2):
                high ^= mul(w[i, k], w[j, l]) ^ mul(w[i, l], w[j, k])
        return low, high

    qx, qy, qz = map(direct, (x, y, z))
    u, t, w = lift(x, qx[0])
    uu, tt, ww = lift(y, qy[0])
    need(evaluate(u, t, w) == qx, "single lift failed")
    need(evaluate(xor(u, uu), xor(t, tt), {p: w[p] ^ ww[p] for p in w}) == qz,
         "pair identity failed")


GENERATOR = (1, 2, 2, 2, 1, 0, 1)


def witness(generator):
    def encode(v):
        return tuple(sum(v[i]*generator[j-i] for i in range(5) if 0 <= j-i <= 6) % 3
                     for j in range(11))
    words = [encode(v) for v in product(range(3), repeat=5)]
    need(Counter(sum(c != 0 for c in u) for u in words) == {0: 1, 6: 132, 9: 110},
         "wrong weight enumerator")
    # Triangle vertices in the zero-sum plane, expressed as (3 e_i - 1).
    # The actual point has first coordinate sqrt(2) times entry 0 / 3,
    # and remaining coordinates given by entries 1: divided by (3 sqrt(3)).
    triangle = [tuple(3*int(a == b)-1 for a in range(3)) for b in range(3)]
    X = [(3,) + tuple(3*int(j == i)*h for j in range(11) for h in triangle[b])
         for i in range(11) for b in range(3)]
    Y = [(4,) + tuple(-h for a in w for h in triangle[a]) for w in words]
    points = [(0,)*34] + X + Y
    need(len(set(points)) == 277, "coincident points")
    need(all(sum(z[i:i+3]) == 0 for z in points for i in range(1, 34, 3)), "wrong plane")
    def squared_27(x, y):
        return (6*(x[0]-y[0])**2 +
                sum((u-v)**2 for u, v in zip(x[1:], y[1:])))
    counts = Counter(squared_27(x, y) for x, y in combinations(points, 2))
    need(set(counts) == {108, 162} and sum(counts.values()) == 38226, "wrong distances")
    return {d//27: m for d, m in sorted(counts.items())}


def main():
    for r in range(0, 45, 2):
        universal(45, r)
    print("Both lift identities verified as Boolean polynomials for 23 even ranks through 44.")
    # A smaller dimension pads by inactive zero coordinates.
    for n in range(5, 46, 2):
        D = n*(n+1)//2
        N = D+2
        need(N > 2*(n+2) and (n+1)*(N-1) < 49*(N-n-1), "ratio threshold")
        need((D % 4 == 2) == (n % 8 == 3), "parity exception")
    need(277*(277+1)//2 % 2 == 1 and 23+22+231 == 276, "final parity")
    for run, reason in [
        (lambda: universal(4, 4, True), "pair identity failed"),
        (lambda: witness((1, 2, 2, 2, 1, 0, 0)), "wrong weight enumerator")
    ]:
        try:
            run()
        except ValueError as error:
            need(str(error) == reason, "unexpected control failure")
        else:
            raise ValueError("damage accepted")
    print("Rejected a missing correction and a damaged code generator.")
    print(json.dumps({"points": 277, "dimension": 23,
                      "squared_distance_counts": witness(GENERATOR),
                      "formal_verification": False}, sort_keys=True))


if __name__ == "__main__":
    main()
