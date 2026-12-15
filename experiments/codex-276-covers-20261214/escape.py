"""An independent residue choice for the Ismailescu–Son even-index pattern."""
from math import gcd, prod

PERIOD = 5040
# Label and first even hit, from the covering classes of Ismailescu–Son,
# J. Integer Sequences 17 (2014), Article 14.8.2, Table 2.
SITES = (
    (2, 4), (5, 6), (13, 8), (17, 12), (29, 2), (41, 4), (61, 2),
    (181, 8), (241, 14), (281, 4), (421, 24), (541, 38), (1009, 90),
    (1601, 34), (2161, 10), (2521, 20), (3041, 74), (8641, 18),
    (20641, 110), (31249, 42), (103681, 54), (109441, 68), (141961, 12),
    (721561, 180), (1461601, 186), (35239681, 6), (764940961, 0),
    (8288823481, 138), (10783342081, 162), (571385160581761, 222),
)


def need(ok):
    if not ok:
        raise ArithmeticError("recurrence control failed")


def pair(u, v):
    return u*u+v*v, v*(2*u+v)


def fibs(length):
    a, b = 0, 1
    for _ in range(length):
        yield a
        a, b = b, a+b


F = list(fibs(PERIOD+2))


def local(p, j):
    """Solve (F[k-1]+vF[k])^2 + (F[k]+vF[k+1])^2 = 0 mod p."""
    if p in (2, 5):
        return 0
    k = j//2
    w = F[k-1] if k else 1
    for t in range(2, 1000):
        i = pow(t, (p-1)//4, p)
        if (1+i*i) % p:
            continue
        for h in [i, -i]:
            a, b = F[k]-h*F[k+1], h*F[k]-w
            if gcd(a, p) == 1:
                u = b*pow(a, -1, p) % p
                x, y = pair(1, u)
                if gcd(p, 3*x+5*y) == 1:
                    return u
    raise ArithmeticError("no local solution")


def build():
    v, m = 0, 1
    for p, j in SITES:
        w = local(p, j)
        v += m*((w-v)*pow(m, -1, p) % p)
        m *= p
    return v, m


def check(v, m):
    # This part needs no primality assumption on the entries of SITES.
    x, y = pair(1, v)
    if m != prod(p for p, _ in SITES) or m % 10 or v % 10:
        return False
    if F[PERIOD] % m or gcd(x, y) != 1 or gcd(3*x+5*y, m) != 1:
        return False
    x, y = x % m, y % m
    for i in range(PERIOD):
        if i % 2 == 0 and gcd(m, x) == 1:
            return False
        x, y = y, (x+y) % m
    return True


def run():
    v, m = build()
    need(check(v, m))
    need(not check(v+10, m))
    need(not check(v, m//2))
    print("v0", v, "\nM", m)
    print("Every even class hit. Class 5 coprime. Both damaged inputs rejected.")
    # Regression for factorization and the projective collision criterion.
    for u, w in [(1, v), (1+m, v), (1, v+m), (12, 5), (47, 6)]:
        x, y = pair(u, w)
        for n in range(100):
            g = u*F[n]+w*F[n+1]
            a = u*(F[n-1] if n else 1)+w*F[n]
            need(x == a*a+g*g and y == g*(2*a+g))
            x, y = x+y, x+2*y
    trials = 0
    for p in (3, 7, 11, 17, 23, 41):
        sets = []
        for j in range(1, p+3):
            roots = set()
            for t in range(p+1):
                x, y = pair(1, t) if t < p else pair(0, 1)
                if (x*F[2*j]+y*F[2*j+1]) % p == 0:
                    roots.add(t)
            need(len(roots) == 2)
            for gap, earlier in enumerate(reversed(sets), start=1):
                need(earlier == roots if F[2*gap] % p == 0 else not earlier & roots)
                trials += 1
            sets.append(roots)
    print("Projective comparisons", trials)


if __name__ == '__main__':
    run()
