"""Small exact end-to-end replays of §7. Run with python3 -IB binary.py.

Trial division and direct finite-field root tests suffice at these small sizes.
All approximations to algebraic numbers are certified by rational inequalities.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, gcd, isqrt, lcm, prod


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)


def linear(x, y, k):
    return (x[0]+k*y[0], x[1]+k*y[1])


def value(f, s, a):
    return sum(b*s**i*a**(len(f)-1-i) for i, b in enumerate(f))


def factors(n):
    f = []
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            f.append((p, e))
        p += 1
    if n > 1:
        f.append((n, 1))
    return f


def balls(f, p, e):
    """Split only by roots of the reduction after removing coefficient content."""
    todo = [(0, 1, f)]
    accepted = []
    while todo:
        t0, step, g = todo.pop()
        if all(x % (p**e) == 0 for x in g):
            accepted.append((t0, step))
            continue
        norm = g
        while all(x % p == 0 for x in norm):
            norm = [x//p for x in norm]
        for r in range(p):
            if sum(x*r**i for i, x in enumerate(norm)) % p:
                continue
            child = [sum(g[j]*comb(j, i)*r**(j-i)*p**i for j in range(i, len(g)))
                     for i in range(len(g))]
            todo.append((t0+step*r, step*p, child))
    check(len(accepted) <= len(f)-1, "p-adic chart count")
    return accepted


def lattices(f, m, omit_reversed):
    """Arrange linear congruences in the two ratio charts and intersect by CRT."""
    constraints = []
    for p, e in factors(m):
        choices = [(1, -t, q) for t, q in balls(f, p, e)]
        if not omit_reversed:
            choices.extend((-t, 1, q) for t, q in balls(f[::-1], p, e))
        check(len(choices) <= 2*(len(f)-1), "two chart count")
        constraints.append(choices)
    for c in product(*constraints):
        x, y = (1, 0), (0, 1)
        for a, b, q in c:
            if q == 1:
                continue
            u, v = a*x[0]+b*x[1], a*y[0]+b*y[1]
            if gcd(u, q) != 1:
                x, y, u, v = y, x, v, u
            t = -v*pow(u, -1, q) % q
            y = linear(y, x, t)
            x = q*x[0], q*x[1]
        for i, j in product(range(-2, 3), repeat=2):
            a, b = i*x[0]+j*y[0], i*x[1]+j*y[1]
            check(value(f, a, b) % m == 0, "CRT lattice contains forbidden value")
        yield x, y


def root(n, d, bits=256):
    """Return a dyadic lower approximation to the positive real d-th root."""
    a = int(n*(1 << (d*bits)))
    lo, hi = 0, 1 << (1+a.bit_length()//d)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**d > a:
            hi = mid
        else:
            lo = mid
    return Q(lo, 1 << bits)


def certify(f, roots, eps):
    """One true root per small disk, by the factorization and disjointness."""
    d = len(f)-1
    check(len(roots) == d, "wrong number of distinct roots")
    for x, y in roots:
        u, v = 0, 0
        for c in reversed(f):
            u, v = x*u-y*v+c, x*v+y*u
        check(u*u+v*v < f[-1]**2*eps**(2*d), "uncertified complex root")
    for (x, y), (u, v) in combinations(roots, 2):
        check((x-u)**2+(y-v)**2 > 4*eps**2, "overlapping root disks")


def boxes(f, S, U, roots, m, eps):
    """Conjugate and identical roots can share their dyadic bound."""
    d = len(f)-1
    M = 2*S+2*U*(1+max(map(abs, f)))
    low = Q(1, abs(f[-1])*M**(d-1))
    groups = {}
    for x, y in roots:
        groups.setdefault((x, abs(y)), []).append((x, y))
    choices = []
    for (x, y), group in groups.items():
        # The imaginary part supplies a lower bound. For x<0 so does the real part.
        lower = max(low, (y-eps)*U, S-max((x+eps)*U, 2*(x+eps)*U))
        bound = Q(1)
        while bound > lower:
            bound /= 2
        while bound < lower:
            bound *= 2
        powers = []
        while bound <= 2*M:
            check(eps <= bound/(16*U), "precision")
            powers.append((group, bound))
            bound *= 2
        choices.append(powers)
    for selected in product(*choices):
        weight = abs(f[-1])*prod(b**len(g) for g, b in selected)
        if m <= weight <= 2**d*m:
            yield [(x, y, b) for g, b in selected for x, y in g]


def gram(S, U, box):
    # The origin is the center. Return an integral Gram matrix and its scale.
    a, b, c = Q(1, 4*S*S), Q(0), Q(1, 4*U*U)
    for x, y, bound in box:
        a += 1/bound**2
        b -= x/bound**2
        c += (x**2+y**2)/bound**2
    scale = lcm(a.denominator, b.denominator, c.denominator)
    a, b, c = [int(t*scale) for t in (a, b, c)]

    def inner(u, v):
        return u[0]*(a*v[0]+b*v[1])+u[1]*(b*v[0]+c*v[1])
    return inner, scale


def enumerate_ball(basis, S, U, box):
    inner, scale = gram(S, U, box)
    d = len(box)
    x, y = basis
    # Rank-two Gauss reduction with exact integer inner products.
    while True:
        a, b, c = inner(x, x), inner(x, y), inner(y, y)
        if a > c:
            x, y = y, x
        elif 2*abs(b) > a:
            y = linear(y, x, -round(Q(b, a)))
        else:
            break
    check(16*a >= scale, "scaled minimum below 1/4")
    det = a*c-b*b
    check(4*det >= 3*a*c > 0, "angle")
    maxnorm2 = 4*(d+2)*scale
    # Coordinate bounds follow by completing the square in the other variable.
    ix, iy = isqrt(maxnorm2*c//det), isqrt(maxnorm2*a//det)
    check(max(ix, iy)**2 <= 128*(d+2), "unexpectedly many basis coefficients")
    for i, j in product(range(-ix, ix+1), range(-iy, iy+1)):
        if a*i*i+2*b*i*j+c*j*j <= maxnorm2:
            yield i*x[0]+j*y[0], i*x[1]+j*y[1]


def replay(label, f0, roots0, power, S, U, scalar, omit_reversed=False):
    # D=F^power, P=scalar*a^d.  Res(D,P)=(lead(D)*scalar)^d.
    f = [1]
    for _ in range(power):
        poly = [0]*(len(f)+len(f0)-1)
        for i, j in product(range(len(f)), range(len(f0))):
            poly[i+j] += f[i]*f0[j]
        f = poly
    d = len(f)-1
    result = abs((f[-1]*scalar)**d)
    M = 2*S+2*U*(1+max(map(abs, f)))
    eps = Q(1, 16*U*abs(f[-1])*M**(d-1))
    certify(f0, roots0, eps)
    roots = roots0*power
    sols = set()
    count = 0
    lattice_count = 0
    for divs in product(*[[p**j for j in range(e+1)] for p, e in factors(result)]):
        m = prod(divs)
        for basis in lattices(f, m, omit_reversed):
            lattice_count += 1
            for box in boxes(f, S, U, roots, m, eps):
                count += 1
                for s, a in enumerate_ball(basis, S, U, box):
                    if S <= s < 2*S and U <= a < 2*U and gcd(s, a) == 1:
                        if abs(value(f, s, a)) == m:
                            sols.add((s, a))

    # Independent box traversal for both the divisor list and the numerator test.
    reference = set()
    exact = set()
    for s, a in product(range(S, 2*S), range(U, 2*U)):
        if gcd(s, a) != 1:
            continue
        y = value(f0, s, a)**power
        if y and result % y == 0:
            reference.add((s, a))
        if y and (scalar*a**d) % y == 0:
            exact.add((s, a))
    check(sols == reference and bool(reference), "divisor list")
    check({(s, a) for s, a in sols if scalar*a**d % value(f, s, a) == 0} == exact,
          "numerator test")
    check(exact, "empty numerator example")
    print(label, "lattices", lattice_count, "balls", count,
          "divisor pairs", len(reference), "numerator pairs", len(exact))
    return sols


if __name__ == "__main__":
    # The first two tests include high powers of two with multiple roots mod 2.
    real = [(sgn*root(17, 2), Q(0)) for sgn in (1, -1)]
    base = [-17, 0, 1]
    replay("real quadratic", base, real, 1, 32, 8, 2**10)
    replay("repeated quadratic", base, real, 2, 32, 8, 2**20)
    # In the reversed chart the pair (23,22) cannot be recovered by s/a mod 2.
    complex_roots = [(Q(-1, 4), sgn*root(7, 2)/4) for sgn in (1, -1)]
    rev = ("complex quadratic", [1, 1, 2], complex_roots, 1, 16, 16, 7*2**10)
    check((23, 22) in replay(*rev), "reversed-chart witness")
    # s^5−2a^5 has a root of multiplicity five mod 5. (7,6) gives 5*251.
    rho, rt = root(2, 5), root(5, 2)
    fifth = [(rho, Q(0))]
    for i, j in product((1, -1), repeat=2):
        fifth.append((rho*(i*rt-1)/4, rho*j*root(10+2*i*rt, 2)/4))
    check((7, 6) in replay("quintic", [-2, 0, 0, 0, 0, 1], fifth, 1, 4, 4, 1255),
          "quintic witness")
    try:
        replay(*rev, omit_reversed=True)
    except ArithmeticError as err:
        check(str(err) == "divisor list", "wrong rejection")
        print("Rejected deliberately omitted reverse chart")
    else:
        raise ArithmeticError("missing chart escaped")
