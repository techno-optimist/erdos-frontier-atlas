"""Coprime starts for all seventeen-prime Fibonacci covers. Python 3.9+."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from math import gcd, lcm, prod

BASE = (3, 4, 5, 8, 9, 10, 15, 18, 20, 24, 30, 60)
EXTRA = [(16, 27, 27, 48, 54), (16, 36, 45, 48, 90),
         (16, 45, 48, 90, 90), (27, 27, 36, 54, 72),
         (27, 27, 36, 54, 108), (36, 45, 72, 90, 90)]
BOUND = 106276436867
pop = int.bit_count if hasattr(int, "bit_count") else lambda i: bin(i).count("1")


def need(ok, *data):
    if not ok:
        raise ArithmeticError(data)


def covers(ranks):
    L = lcm(*ranks)
    full = (1 << L)-1
    masks = [tuple((full//((1 << r)-1)) << i for i in range(r)) for r in ranks]
    widths = [gcd(lcm(*ranks[:j]), r) for j, r in enumerate(ranks)]

    def visit(u, path):
        j = len(path)
        if not u:
            need(j == len(ranks))
            yield path
            return
        if sum(max(pop(u & m) for m in row) for row in masks[j:]) < pop(u):
            return
        for m in masks[j][:widths[j]]:
            if m & u:
                yield from visit(u & ~m, path+(m,))
    yield from visit(full, ())


@lru_cache(None)
def labels(r):
    a, b = 0, 1
    previous = []
    for _ in range(r):
        previous.append(a)
        a, b = b, a+b
    for h in previous[1:]:
        while gcd(a, h) > 1:
            a //= gcd(a, h)
    p = 2
    out = []
    while p*p <= a:
        if a % p == 0:
            out.append(p)
            while a % p == 0:
                a //= p
        p += 1
    if a > 1:
        out.append(a)
    return tuple(out)


def normalize(rows):
    shift, L, out = 0, 1, []
    for p, r, i in sorted(rows):
        g = gcd(L, r)
        h = (i+shift) % r
        shift -= (h//g)*pow(L//g, -1, r//g)*L
        L *= r//g
        shift %= L
        need((i+shift) % r == h % g)
        out.append((p, r, h % g))
    return tuple(out)


def expand(ranks, masks):
    L = lcm(*ranks)
    full = (1 << L)-1
    covered = twice = 0
    for m in masks:
        twice |= covered & m
        covered |= m
    need(covered == full)
    options = []
    for r, mask in zip(ranks, masks):
        bits = mask & ~twice
        need(bits)
        first = (bits & -bits).bit_length()-1
        d = L
        while bits and d > r:
            d = gcd(d, (bits & -bits).bit_length()-1-first)
            bits &= bits-1
        row = []
        for u in range(r, d+1, r):
            if d % u:
                continue
            for p in labels(u):
                row.append((p, u, first % u, full//((1 << u)-1) << (first % u)))
        options.append(row)
    options.sort(key=len)
    used, path = set(), []

    def visit(hits):
        if len(path) == len(ranks):
            if hits == full:
                yield normalize(path)
            return
        for p, u, i, m in options[len(path)]:
            if p in used:
                continue
            used.add(p)
            path.append((p, u, i))
            yield from visit(hits | m)
            path.pop()
            used.remove(p)
    yield from visit(0)


def orbits():
    result = defaultdict(set)
    totals = []
    for extra in EXTRA:
        ranks = tuple(sorted(BASE+extra))
        count = 0
        for masks in covers(ranks):
            count += 1
            for rows in expand(ranks, masks):
                result[tuple((p, r) for p, r, _ in rows)].add(tuple(i for _, _, i in rows))
        totals.append(count)
        print('saturated', extra, count, 'orbits')
    need(totals == [768, 768, 2304, 768, 384, 2304])
    return result


def reduce_basis(x, y):
    a, b = x
    c, d = y
    s = a*a+b*b
    t = c*c+d*d
    while True:
        if s > t:
            a, b, c, d, s, t = c, d, a, b, t, s
        m = (a*c+b*d+s//2)//s
        if not m:
            return (a, b), (c, d)
        c -= m*a
        d -= m*b
        t = c*c+d*d


@lru_cache(None)
def coeff(p, i):
    a, b = 1, 0
    for _ in range(i):
        a, b = b, (a+b) % p
    return a, b


def basis(table, res):
    X, Y = (1, 0), (0, 1)
    for (p, _), i in zip(table, res):
        a, b = coeff(p, i)
        s = (a*X[0]+b*X[1]) % p
        if s == 0:
            X, Y = Y, X
            s = (a*X[0]+b*X[1]) % p
        h = -(a*Y[0]+b*Y[1])*pow(s, -1, p) % p
        X, Y = (p*X[0], p*X[1]), (Y[0]+h*X[0], Y[1]+h*X[1])
    X, Y = reduce_basis(X, Y)
    need(abs(X[0]*Y[1]-X[1]*Y[0]) == prod(p for p, r in table))
    return X, Y


def short(table, residues, limit):
    period = lcm(*(r for p, r in table))
    need(prod(p for p, r in table) > 2*limit**2)
    small = set()
    for res in residues:
        X, Y = basis(table, res)
        for shift in range(period):
            a, b = X
            if a*b > 0 and max(abs(a), abs(b)) <= limit and gcd(a, b) == 1:
                small.add((abs(a), abs(b)))
            c, d = Y
            X, Y = reduce_basis((b, a+b), (d, c+d))
    return sorted(small)



def grouped(data):
    # Keep all extensions for one representative of each common shift orbit.
    result = defaultdict(set)
    for table, sigs in data.items():
        for sig in sigs:
            shift, L, key = 0, 1, []
            extra = []
            for (p, r), i in zip(table, sig):
                if r not in BASE:
                    extra.append((p, r, i))
                    continue
                g = gcd(L, r)
                h = (i+shift) % r
                shift -= (h//g)*pow(L//g, -1, r//g)*L
                L *= r//g
                shift %= L
                key.append(h % g)
            need(len(key) == 12 and L == 360)
            for j in range(0, lcm(*(r for p, r in table)), L):
                result[tuple(key)].add(tuple((p, (i+shift+j) % r)
                                             for p, r, i in extra))
    return result


def outcomes(rows, extra):
    # Each bit is one of the possible extensions of this common pattern.
    full = (1 << len(rows))-1
    cols = {p: defaultdict(int) for p in extra}
    for i, row in enumerate(rows):
        for p, h in row:
            cols[p][h] |= 1 << i
    steps = []
    for p in sorted(extra, key=lambda p: -pop(sum(cols[p].values()))):
        wild = full ^ sum(cols[p].values())
        step = [(wild, p+1-len(cols[p]))]
        steps.append(step+[(wild | hit, 1) for hit in cols[p].values()])

    @lru_cache(None)
    def rec(j, mask):
        if j == len(steps):
            return {pop(mask): 1}
        acc = defaultdict(int)
        for hits, mult in steps[j]:
            for a, b in rec(j+1, mask & hits).items():
                acc[a] += mult*b
        return acc
    out = rec(0, full)
    rec.cache_clear()
    return out


def density(data):
    core = {p for t in data for p, r in t if r in BASE}
    extra = {p for t in data for p, r in t if r not in BASE}
    need(len(core) == 12 and len(extra) == 14 and not core & extra)
    denom = prod(p+1 for p in core | extra)
    total = Counter()
    groups = grouped(data)
    need(Counter(map(len, groups.values())) == {132: 192, 60: 192})
    for rows in groups.values():
        total.update(outcomes(rows, extra))
    need(sum(total.values()) == len(groups)*prod(p+1 for p in extra))
    for n in total:
        total[n] *= 360
    total[0] = denom-sum(v for i, v in total.items() if i)
    # Independent first moment and direct pair intersection check.
    single = sum(lcm(*(r for p, r in t))*len(rs)*
                 (denom//prod(p+1 for p, r in t)) for t, rs in data.items())
    need(single == sum(i*v for i, v in total.items()))
    pair = 0
    for rows in groups.values():
        terms = list(rows)
        for i, u in enumerate(terms):
            rule = dict(u)
            for v in terms[:i]:
                if all(rule.get(p, h) == h for p, h in v):
                    pair += prod(p+1 for p in extra-set(dict(u+v)))
    need(720*pair == sum(i*(i-1)*v for i, v in total.items()))
    num = denom-total[0]
    need(set(total) == set(range(10)) and total[9] == 29859840)
    need(num == 56508538249861725524931508190540150702991581105953996800, num)
    print("Assignments by number of prime sets", sorted(total.items()))
    print("Relative density", Fraction(num, denom), float(Fraction(num, denom)))


def replay():
    data = orbits()
    need(len(data) == 22)
    print(len(data), 'sets')
    n, pairs = 0, []
    for table, residues in sorted(data.items(), key=lambda t: prod(p for p, r in t[0])):
        L = lcm(*(r for p, r in table))
        n += L*len(residues)
        hit = short(table, residues, BOUND)
        pairs.extend(hit)
        print(L, len(residues), [p for p, r in table if r not in BASE], hit)
    need(n == 13271040)
    need(sorted(pairs) == [(BOUND, 35256392432), (BOUND, 71020044435)])
    print(n, 'residue systems', pairs)
    density(data)


if __name__ == '__main__':
    replay()
