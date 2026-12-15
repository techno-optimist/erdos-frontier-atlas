"""Fixed Taylor ranks, rational margins and small exact quotient lattice tests."""

from fractions import Fraction as Q
from math import comb


ROWS = {
    1: [(4, 0), (6, 0), (7, 1), (8, 2), (9, 3)],
    2: [(6, 0, 0), (7, 2, 0), (9, 3, 0), (11, 4, 0),
        (12, 6, 0), (13, 7, 1), (14, 8, 2)],
}


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def det(matrix):
    a = [list(map(Q, row)) for row in matrix]
    n = len(a)
    out = Q(1)
    for i in range(n):
        pivot = next((j for j in range(i, n) if a[j][i]), None)
        if pivot is None:
            return Q(0)
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            out *= -1
        head = a[i][i]
        out *= head
        a[i] = [v/head for v in a[i]]
        for j in range(i+1, n):
            if a[j][i]:
                a[j] = [x-a[j][i]*y for x, y in zip(a[j], a[i])]
    return out


def jet(h, i, j, k):
    return comb(i, k)*comb(3*h+i-k, j) if i >= k else 0


def rank_test(m, I, b):
    A = [[jet(h, i, j, k) for i in range(I+1) for h in range(m+1)]
         for k, rows in enumerate(b) for j in range(rows)]
    n = (m+1)*(I+1)
    check(len(A) == n and all(len(row) == n for row in A), "shape")
    result = abs(det(A))
    check(result != 0, "singular")
    return result


def schedule(I, x, u, p, printed, mixed, target):
    D = len(ROWS[I])
    N = (I+1)*(D+1)
    alpha, beta, chi = 1-x-u, 1-3*x-u, 1+x
    sigma = beta-u
    check(alpha > 0 and u <= sigma and beta > p, "corner")
    check(max(1-3*x-p, sigma) < p < x, "interval scale")
    check(2-10*x < 0, "line margin")
    r = (1-Q(13, 8)*x-Q(1141, 480)*u)/Q("5.9")
    small = u+r+max(x, sigma)/mixed
    check(small + Q(".00002") < x and x/(1+x) < target, "total exponent")
    cheapest = sorted((p*j+k*chi, k) for k in range(I+1) for j in range(N))[:N]
    counts = tuple(sum(j == k for _, j in cheapest) for k in range(I+1))
    check(counts == ROWS[I][-1], "active rows")
    V = N*(D*beta+I*alpha)/2-sum(w for w, _ in cheapest)
    check(V == Q(printed[0]) < 0, "full determinant")
    print("degrees", D, I, "small branch", small, "full exponent", V)
    for m in range(D+1):
        l = D-m+1 if m else 0
        a1 = I*(Q(N, 2)-l)
        a2 = N*Q(D, 2)-comb(l, 2)
        check(max(-a1-a2+2*l*m, -a1-3*a2+3*l*m+I*N,
                  -a1/2-5*a2/2+2*l*m+l*I) < 0, "slope")
        if not m:
            continue
        b = ROWS[I][m-1]
        determinant = rank_test(m, I, b)
        W = max(p*(rows-1)+k*chi for k, rows in enumerate(b) if rows)
        L = I*alpha+m*min(u, sigma)-W
        exponent = V-l*L-comb(l, 2)*(beta-p)
        check(exponent == Q(printed[m]) < 0, "projected determinant")
        print("factor", m, "absolute minor", determinant, "quotient exponent", exponent)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def add(a, b, k):
    return [x+k*y for x, y in zip(a, b)]


def perp(w, basis):
    for v in basis:
        w = add(w, v, -dot(w, v)/dot(v, v))
    return w


def orthogonalize(basis):
    vectors = []
    for b in basis:
        vectors.append(perp(b, vectors))
    return vectors


def reduced_vector(basis):
    """Exact small LLL with column transformations."""
    n = len(basis)
    basis = [list(w) for w in basis]
    transforms = [[int(i == j) for j in range(n)] for i in range(n)]
    i = 1
    while i < n:
        stars = orthogonalize(basis)
        for j in reversed(range(i)):
            t = -round(dot(basis[i], stars[j])/dot(stars[j], stars[j]))
            basis[i] = add(basis[i], basis[j], t)
            transforms[i] = add(transforms[i], transforms[j], t)
        x, y = stars[i-1:i+1]
        mu = dot(basis[i], x)/dot(x, x)
        if dot(y, y) >= (Q(3, 4)-mu**2)*dot(x, x):
            i += 1
        else:
            for a in (basis, transforms):
                a[i], a[i-1] = a[i-1], a[i]
            i = max(1, i-1)
    check(abs(det(transforms)) == 1, "transformation")
    return basis[0], transforms[0]


def volume_squared(basis):
    return det([[dot(x, y) for x in basis] for y in basis])


def project(I, J=None):
    # Synthetic F=A^J−q, D=2. Multiples with both q and A shifts.
    if J is None:
        J = I
    # Set U=Q_0=Z=t_0=1. Work exactly with powers of two.
    D, rho, delta = 2, Q(1, 128), Q(1, 2**20)
    rows = [(j, k) for k in range(I+1) for j in range(3*D+I-k+1)]
    columns = {(h, i): [rho**j*delta**k*jet(h, i, j, k) for j, k in rows]
               for h in range(D+1) for i in range(I+1)}
    shifts = [add(columns[j, J+i], columns[j+1, i], -1)
              for i in range(I-J+1) for j in (0, 1)]
    other = [v for (h, i), v in columns.items() if i < J or h == D]
    orth = orthogonalize(shifts)
    lattice = [perp(v, orth) for v in other]
    check(volume_squared(list(columns.values()))
          == volume_squared(shifts)*volume_squared(lattice) > 0, "covolumes")
    # Check evaluation on F at T=E=0 and a second rational point.
    t = (1+Q(1, 64))**J
    y = (1+Q(1, 64))**3
    check(y**J == t**3, "synthetic factor")
    for T, E in [(Q(0), Q(0)), ((t-1)/rho, (y-t)/delta)]:
        ev = [T**j*E**k for j, k in rows]
        for v, w in zip(other, lattice):
            check(dot(v, ev) == dot(w, ev), "evaluation")
            check(all(dot(w, shift) == 0 for shift in shifts), "orthogonality")
    short, coeff = reduced_vector(lattice)
    lifted = [sum(c*row[j] for c, row in zip(coeff, other)) for j in range(len(rows))]
    check(perp(lifted, orth) == short, "lift")
    check(0 < dot(short, short)*len(rows)*4**D < 1, "smallness")
    check(lifted[0] == short[0] == 0, "vanishing at integral witness")
    print("Exact projected lattice and lift passed, I, J =", I, J)
    if J < I:
        missed = perp(shifts[-1], orthogonalize(shifts[:2]))
        check(dot(missed, missed) > 0 and not any(perp(shifts[-1], orth)),
              "missing A-shift test")
        print("Detected spurious second equation when A-shifts were omitted")


if __name__ == "__main__":
    schedule(1, Q(".21735"), Q(".1074"), Q(".2173"),
             ["-.85875", "-1.745", "-.21245", "-.00945", "-.04950", "-.33260"],
             5, Q(5, 28))
    schedule(2, Q(".20999"), Q(".1059"), Q(".20995"),
             ["-1.10832", "-5.21669", "-2.88150", "-1.68172",
              "-.20268", "-.03567", "-.13094", "-.48849"], 6, Q(21, 121))
    project(1)
    project(2)
    project(3, 2)
    try:
        rank_test(4, 2, (10, 5, 0))
    except ArithmeticError as err:
        check(str(err) == "singular", "wrong rejection")
        print("Rejected cheaper singular minor")
    else:
        raise ArithmeticError("damaged rank test survived")
