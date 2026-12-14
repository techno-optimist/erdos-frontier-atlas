"""Arithmetic controls for listing.md. No dependency outside the standard library."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def check(condition, what):
    if not condition:
        raise ArithmeticError(what)


def rejects(what, fn, *args):
    try:
        fn(*args)
    except ArithmeticError:
        print("Rejected", what)
        return
    raise ArithmeticError("damaged control survived: " + what)


def schedule(x=Q(".2151"), u=Q(".0925"), r=Q(".215"), eta=Q(".00001")):
    # Worst vertices follow from the slopes in the text.
    s = 1-3*x-2*u
    ub = 1-3*x-r
    a = 1-x-u
    adic = u+a/8+max(s, x)/6
    det = [30*(s+u)+6*a-i*(1+x)-r*(comb(i, 2)+comb(12-i, 2))
           for i in range(7)]
    check(max(det) < 0, "twelve columns")
    check(adic+2*eta < x and r < x, "margin")
    check(s < r and ub < r and 5*ub < 4*x, "divided differences")
    check(x/(1+x) < Q(14, 79), "subpower allowance")
    check((adic, max(det), det.index(max(det))) == (Q(".2149"), -Q(".0099"), 3),
          "reported exponents")
    print("Two-adic and rational maxima", adic, max(det), "power", x/(1+x))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def add(a, b, k):
    return [x+k*y for x, y in zip(a, b)]


def inverse(mat):
    n = len(mat)
    a = [[Q(x) for x in row] + [Q(i == j) for j in range(n)]
         for i, row in enumerate(mat)]
    for i in range(n):
        pivot = next(j for j in range(i, n) if a[j][i])
        a[i], a[pivot] = a[pivot], a[i]
        a[i] = [x/a[i][i] for x in a[i]]
        for j in range(n):
            if i != j:
                a[j] = add(a[j], a[i], -a[j][i])
    return [row[n:] for row in a]


def lll(basis):
    """Exact elementary reduction. Recompute orthogonalizations on this small test."""
    b = [list(row) for row in basis]
    n = len(b)

    def gs():
        ortho = []
        for a in b:
            w = a[:]
            for z in ortho:
                w = add(w, z, -dot(a, z)/dot(z, z))
            ortho.append(w)
        return ortho

    i = 1
    while i < n:
        orth = gs()
        for j in reversed(range(i)):
            b[i] = add(b[i], b[j], -round(dot(b[i], orth[j])/dot(orth[j], orth[j])))
        orth = gs()
        x, y = orth[i-1], orth[i]
        mu = dot(b[i], x)/dot(x, x)
        if dot(y, y) >= (Q(3, 4)-mu**2)*dot(x, x):
            i += 1
        else:
            b[i-1], b[i] = b[i], b[i-1]
            i = max(1, i-1)
    return b


def dual(reverse=False):
    # y^2=x. On y≡c mod p the row (1,y,x,xy) is a cubic in (y−c)/p.
    p, c = 1009, 2
    M = (1, 16, 16, 256)
    B = [[p**i*comb(j, i)*c**(j-i) if i <= j else 0 for j in range(4)]
         for i in range(4)]
    check(Q(16*16*256, p**6) < Q(1, 2**16*4**4), "dual volume")
    # With B a row basis, the dual basis vectors are columns of B^−1.
    C = inverse(B)
    if reverse:
        C = list(map(list, zip(*C)))
    reduced = lll([[M[i]*C[i][j] for i in range(4)] for j in range(4)])
    b = reduced[0]
    check(0 < dot(b, b) < Q(1, 4), "short vector")
    w = [a/m for a, m in zip(b, M)]
    check(all(dot(row, w).denominator == 1 for row in B), "wrong dual")
    for t in range(-6, 7):
        y = c+p*t
        out = dot((1, y, y*y, y**3), w)
        check(out.denominator == 1 and (t != 0 or out == 0), "dual relation")
    print("Scaled dual, exact rank-four reduction passed")


def truncated_surface():
    # Lift about an arbitrary odd l0 and z=0, then substitute actual displacements.
    prec, m, h, l0, a, d = 34, 4, 8, 5, 7, 3
    mod, H = 2**prec, 2**h
    indices = sorted(((i, j) for i in range(prec//m+1) for j in range(prec//h+1)
                      if m*i+h*j < prec), key=lambda z: (sum(z), z))

    def multiply(x, y):
        out = {}
        for (i, j), a0 in x.items():
            for (u, v), b0 in y.items():
                if m*(i+u)+h*(j+v) < prec:
                    t = i+u, j+v
                    out[t] = (out.get(t, 0)+a0*b0) % mod
        return out

    def F(B):
        l = {(0, 0): l0, (1, 0): 1}
        prod = multiply(multiply(B, B), multiply(B, multiply(l, l)))
        extra = {(0, 0): a, (0, 1): -3*a, (0, 2): 2*a}
        return {k: (d*prod.get(k, 0)+extra.get(k, 0)-d*H*H*B.get(k, 0)) % mod
                for k in indices}

    b0 = 1
    for bit in range(1, prec):
        if (d*b0**3*l0**2+a-d*H*H*b0) & (1 << bit):
            b0 += 1 << bit
    B = {(0, 0): b0}
    inv = pow(3*d*b0**2*l0**2-d*H**2, -1, mod)
    for k in indices[1:]:
        B[k] = -inv*F(B)[k] % mod
    check(not any(F(B).values()), "series lift")
    for x, y in product(range(-3, 4), range(-2, 4)):
        t, z = x << m, y << h
        b = sum(val*t**i*z**j for (i, j), val in B.items()) % mod
        A = (z-1)*pow(b, -1, mod) % mod
        check((d*b*b*(l0+t)**2+a*A*(2*A*b+1)-d*H**2) % mod == 0,
              "surface evaluation")
    print("Two-variable lift", len(B), "coefficients modulo", mod)


def twelve(omit_error=False):
    U, a, Z, H = 8, 11, 32, 128
    Q0, t0, rho, delta = Q(Z**3, H**2), Q(3, 4), Q(1, 16), Q(3, 128)

    def coeff(i, b, j, e):
        if e > b or j > 3*i+b-e:
            return Q(0)
        k = 3*i+b-e
        return U**5*Q0**i*Z**b*delta**e*comb(k, j)*rho**j*t0**(k-j)

    rows = [(j, e) for e in (0, 1) for j in range(17-e)]
    cols = list(product(range(6), range(2)))
    C = [[coeff(i, b, j, e) for i, b in cols] for j, e in rows]
    # A nonsingular 12-by-12 submatrix chosen by distinct leading degrees.
    inverse([C[3*i+b] for i, b in cols])
    for t, e in product([Q(0), Q(3, 7), Q(1)], repeat=2):
        s = a*Q0*(t0+rho*t)**3
        A = Z*(t0+rho*t+delta*e)
        witness = [t**j*e**b*(0 if omit_error and b else 1) for j, b in rows]
        for (i, b), col in zip(cols, zip(*C)):
            check(Q(a, U)**5*dot(witness, col) == s**i*a**(5-i)*A**b, "row error")
    print("Polynomial rows 33 by 12 passed")


def balls(f, p, e):
    """Brute-force roots mod small p suffice in these controls."""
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
    check(len(accepted) <= len(f)-1, "ball count")
    return accepted


def charts(omit_second=False):
    total = 0
    for f in ([-17, 0, 1], [1, 1, 2], [3, 0, -6, 0, 3], [2, 6, 6, 2],
              [0, 1, 0, 0, 1], [3, 0, 0, 0, 0, -1]):
        for p, e in ((2, 7), (3, 4), (5, 2), (7, 2)):
            chart1 = balls(f, p, e)
            chart2 = [] if omit_second else balls(f[::-1], p, e)
            mod = p**e
            for s, a in product(range(mod), repeat=2):
                hit = (any((s-u*a) % v == 0 for u, v in chart1) or
                       any((a-u*s) % v == 0 for u, v in chart2))
                value = sum(c*s**i*a**(len(f)-1-i) for i, c in enumerate(f))
                check(not hit or value % mod == 0, "lattice extraneous residue")
                if s % p or a % p:
                    check(hit == (value % mod == 0), "primitive residue lost")
                total += 1
    print("Chart residue pairs checked", total)


if __name__ == "__main__":
    schedule()
    dual()
    truncated_surface()
    twelve()
    charts()
    rejects("short interval exponent", schedule, Q(".2151"), Q(".0925"), Q(".214"))
    rejects("transposed dual", dual, True)
    rejects("missing error block", twelve, True)
    rejects("missing reversed chart", charts, True)
