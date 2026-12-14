
"""P1100 · S:gap:1100:3028b7c3. Exact local checks, no search or file writes."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product

P = ((1, 2, 4, 8, 16, 22), (1, 2, 4, 8, 16, 1), 10)
Q = (P[0], (1, 2, 4, 8, 16, 32), 43)
FOUR = ((1, 2, 4, 6), (8, 4, 2, 1), 3)
ZERO = ((1,), (1,), 0)
ONE = ((1,), (1,), 1)
MP = ((8, 3), (16, 5))
MQ = ((5, 16), (3, 8))
MF = ((6, 2), (3, 1))
I = ((1, 0), (0, 1))


def require(condition, why):
    if not condition:
        raise ValueError(why)


def dot(weights, mask):
    return sum(w for i, w in enumerate(weights) if mask >> i & 1)


def matrix(data, expected):
    a, b, t = data
    base = sum(a) + 1
    groups = [[] for _ in range(base)]
    for mask in range(1 << len(a)):
        groups[dot(a, mask)].append((dot(b, mask), mask))
    for group in groups:
        require(group and len(group) == len(set(z for z, _ in group)), "tie ambiguity")
    digits = [[[], []], [[], []]]
    for carry, x in product(range(2), range(base)):
        out, y = divmod(x + t + carry, base)
        if not max(groups[x])[1] & min(groups[y])[1]:
            digits[carry][out].append(x)
    got = tuple(tuple(map(len, row)) for row in digits)
    require(got == expected, "incorrect matrix")
    return digits


def times(a, b):
    return tuple(tuple(sum(a[i][j] * b[j][k] for j in range(2))
                       for k in range(2)) for i in range(2))


def direct(word, predicted, offset=1):
    """Independently sort *all* sums, including rival representations."""
    a = []
    b = []
    radix, code, shift = 1, 1, 0
    for lead, tie, t in word:
        a.extend(radix * w for w in lead)
        b.extend(code * w for w in tie)
        shift += radix * t
        radix *= 1 + sum(lead)
        code *= 1 << len(lead)
    weights = [2 * code * u + v for u, v in zip(a, b)]
    bit = 1 << len(weights)
    sums = [0]
    for w in weights + [2 * code * shift - offset * code]:
        sums.extend(v + w for v in sums[:])
    order = sorted(range(len(sums)), key=sums.__getitem__)
    disjoint = success = 0
    for x, y in zip(order, order[1:]):
        require(sums[x] < sums[y], "coincident sums")
        if x & y:
            continue
        disjoint += 1
        if x & bit and not y & bit and dot(a, x) + shift == dot(a, y):
            success += 1
    require(success == predicted, "wrong number of shifted boundaries")
    return len(weights) + 1, disjoint, success


def upper(limit=F(1852641, 10**6), off=F(149, 1000)):
    a, b = F(237, 1000), F(465, 1000)
    require(a+b+2*off == 1 and 0 < off**2 < a*b, "invalid law")
    z2, d = off**2/(a*b), a+off
    x, s, t = F(149, 351), F(68, 57), F(213, 481)
    j = (1+x)*(2+s+1/s)
    r0 = j * (1+(z2*s/x)**2) * b**2 / (1-d)**4
    r1 = j * a**2 / (s*d**4)
    require(r0 < r1, "wrong slope")
    require(r0**213 * r1**134 < limit**1388, "kernel inequality")
    require((1+t)**694 < t**213 * limit**694, "small-side inequality")
    return r0, r1


def round_check(weights, exponent):
    """Test the common-shift reduction in limit.md on a complete order."""
    k = len(weights)
    h = 1 << exponent
    a, b = zip(*(divmod(2*k*u, h) for u in weights))
    rows = sorted((dot(weights, r), r) for r in range(1 << k))
    tags = defaultdict(list)
    for _, r in rows:
        tags[dot(a, r)].append((dot(b, r), r))
    wins = defaultdict(set)
    for (small, x), (big, y) in zip(rows, rows[1:]):
        require(big > small, "non-strict input")
        if not x & y and h <= big-small < 2*h:
            low, high = dot(a, x), dot(a, y)
            require(k < high-low < 5*k, "outside bins")
            require(max(tags[low])[1] == x and min(tags[high])[1] == y,
                    "non-extremal pair")
            require(low not in wins[high-low], "duplicated low")
            wins[high-low].add(low)
    return sum(map(len, wins.values()))


def two_copies(word):
    """Check both encodings on a pair family that has nontrivial layers."""
    a, b, t = [], [], 0
    p = q = 1
    for lead, tie, digit in word:
        a.extend(p*z for z in lead)
        b.extend(q*z for z in tie)
        t += digit * p
        p *= 1+sum(lead)
        q *= 1 << len(lead)
    all_bits = (1 << len(a)) - 1
    target = sum(a) - t
    groups = defaultdict(list)
    for r in range(all_bits+1):
        groups[dot(a, r)].append((dot(b, r), r))
    layers = defaultdict(dict)
    for key in range(p-t):
        x = max(groups[key])[1]
        y = min(groups[key+t])[1]
        if x & y:
            continue
        c = all_bits ^ (x | y)
        sizes = bin(x).count("1"), bin(y).count("1")
        require(c not in layers[sizes], "repeated complement")
        layers[sizes][c] = x
    n = 0
    for fam in layers.values():
        first, second = set(), set()
        for c, u in product(fam, repeat=2):
            y = fam[c] | (c & u)
            z = fam[c] | (c & ~u)
            v = c ^ u
            ell = dot(a, y)
            require(ell+dot(a, z) == target, "label sum")
            require(2*ell-target == dot(a, u)-dot(a, v), "label difference")
            first.add((ell, v))
            second.add((y, z, u & ~c))
        require(len(first) == len(second) == len(fam)**2, "lost injectivity")
        n += len(first)
    return n


def main():
    for name, data, mat in [
        ("P", P, MP), ("Q", Q, MQ), ("four", FOUR, MF),
        ("zero", ZERO, ((1, 0), (1, 1))), ("one", ONE, ((1, 1), (0, 1)))
    ]:
        print(name, matrix(data, mat))
    m = times(MP, MQ)
    require(m == ((49, 152), (95, 296)), "product")
    require(m[0][0]*m[1][1]-m[0][1]*m[1][0] == 64 and
            m[0][0]+m[1][1] == 345, "characteristic polynomial")
    lo, hi = F(162729184785, 10**11), F(162729184786, 10**11)
    require(0 < 2*lo**6-19 and (2*lo**6-19)**2 < 329 < (2*hi**6-19)**2,
            "decimal enclosure")
    require(7 > (7+3*F(9, 4))/2 and F(9, 4)**2 > 5, "golden ratio")
    for r in range(1, 5):
        print("four / atoms, all disjoint, counted", direct([FOUR]*r, 6 * 7**(r-1)))
    for word, expected in (([P], 8), ([Q], 5), ([P, Q], 49), ([Q, P], 296)):
        print("six / atoms, all disjoint, counted", direct(word, expected))
    print("R0, R1", upper())
    print("two-copy ordered pairs", two_copies([Q, P]))
    checks = 0
    for w in combinations(range(1, 18), 4):
        if len({dot(w, r) for r in range(16)}) == 16:
            checks += sum(round_check(w, j) for j in range(sum(w).bit_length()))
    print("rounded pairs", checks)
    failures = [
        (lambda: matrix((P[0], Q[1], P[2]), MP), "incorrect matrix"),
        (lambda: matrix((P[0], P[0], P[2]), MP), "tie ambiguity"),
        (lambda: direct([P, Q], 49, offset=-1), "wrong number of shifted boundaries"),
        (lambda: upper(F(1852640, 10**6)), "kernel inequality"),
        (lambda: upper(off=F(1, 2)), "invalid law"),
    ]
    for run, why in failures:
        try:
            run()
        except ValueError as e:
            require(str(e) == why, "unexpected rejection")
        else:
            raise ValueError("accepted planted error")
    print("PASS P1100 S:gap:1100:3028b7c3 / five controls rejected")


if __name__ == "__main__":
    main()
