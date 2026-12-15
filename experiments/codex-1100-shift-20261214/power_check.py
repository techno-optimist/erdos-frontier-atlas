
"""Exact certificates for mixed prime powers in P1100, with control failures."""
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

TABLES = run_path(str(Path(__file__).with_name("laws.py")))["TABLES"]


def need(ok, why):
    if not ok:
        raise ValueError(why)


def norm(xs):
    need(min(xs) > 0, "positive probabilities required")
    return [F(x, sum(xs)) for x in xs]


def check(e, data, charge=True):
    matrix, vx, vy, split, tilt = data
    ix = range(e+1)
    x, y = norm(vx), norm(vy)
    z = y[::-1]
    need(len(x) == len(y) == e+1, "length")
    K = [[0]*(e+1) for _ in ix]
    alpha = [[F(1)]*(e+1) for _ in ix]
    S = [[F(1)]*(e+1) for _ in ix]
    i = j = k = 0
    for c in ix:
        for u in range(c, e+1):
            K[c][u] = K[u][c] = F(matrix[i])
            i += 1
            if c == u:
                continue
            S[c][u] = F(tilt[j], 10000)
            S[u][c] = 1/S[c][u]
            j += 1
            if 2*u-c <= e:
                if charge:
                    alpha[c][u] = F(split[k], 10000)
                    alpha[2*u-c][u] = 1-alpha[c][u]
                k += 1
    need((i, j, k) == (len(matrix), len(tilt), len(split)), "shape")
    need(min(matrix+tilt) > 0, "positive kernel required")
    A = deepcopy(K)
    for i in ix:
        need(A[i][i] > 0, "not positive definite")
        for j in range(i+1, e+1):
            for k in range(i+1, e+1):
                A[j][k] -= A[i][k] * A[j][i] / A[i][i]
    for u in ix:
        need(min(alpha[c][u] for c in ix) > 0, "invalid sharing")
        for v in ix:
            need(sum(alpha[c][u] for c in ix if abs(c-u) == v) <= 1,
                 "ambiguous first encoding")
    row = list(map(sum, K))
    cost, count = 0, 0
    for c in ix:
        for d in range(c+1):
            subtotal = F(0)
            for u in ix:
                if min(c, u) != d:
                    continue
                h = S[c][u] * K[c][u] * sum(row) / (row[c]*row[u])
                subtotal += h*h / (x[abs(c-u)] * alpha[c][u])
            for a in sorted({0, e-c}):
                cost = max(cost, subtotal / (y[a+d]*z[a+c-d]))
                count += 1
    need(cost**500 < (e+1)**1771, "local inequality")
    return count, int(cost * 1000000) + 1


def binary():
    a, b, u = F(237, 1000), F(465, 1000), F(149, 1000)
    x, s = F(149, 351), F(68, 57)
    z2 = u*u/(a*b)
    tilt2 = z2 * s**2 / x
    Q = [b/(b+u)**2, a/(a+u)**2]
    verify = run_path(str(Path(__file__).with_name("verify.py")))
    R = verify["upper"]()
    for c in range(2):
        for d in range(c+1):
            for A in sorted({0, 1-c}):
                cost = sum(Q[c]**2 * z2**abs(c-j) * tilt2**(j-c)
                           * (1+x)/x**abs(c-j) for j in range(2) if min(c, j) == d)
                prob = s**(A+d) * s**(1-A-c+d) / (1+s)**2
                need(cost == R[c]*prob, "binary local ratio")


def constants():
    binary()
    # Diagonal construction for e>=6. Bound sqrt(7) strictly above.
    s = F(264576, 100000)
    need(s*s > 7 and (F(13, 7)*(1+6*s))**1000 < 7**1771, "diagonal cost")
    # Derivative of log of the squared base in log u, u=e+1>=7.
    need(F(1, 13)+F(3, 2)+F(1, 6) < F(1771, 1000), "derivative")
    # Use binary constants from count.md.
    a, b, u = F(237, 1000), F(465, 1000), F(149, 1000)
    d, x, s = a+u, F(149, 351), F(68, 57)
    ratio = (a/b)**2*((1-d)/d)**4/s/(1+(u*u*s/(a*b*x))**2)
    need(1 < ratio and ratio**29 * F(213, 481)**2 < 1, "mixing slopes")
    # A strictly smaller base on binary digits, retaining slack for logarithms.
    L = F(18526409, 10**7)
    verify = run_path(str(Path(__file__).with_name("verify.py")))
    r0, r1 = verify["upper"](L)
    need(r1/r0 == ratio, "slope mismatch")
    need(F(1771, 2000)*F(29, 30)+F(1, 30) < F(8894, 10000), "power saving")
    need(2**8894 < L**10000, "global slack")
    need(F(1852641, 10**6)**62500 < 2**55599, "beta bound")
    # Regular-injection bound at e=2, including its decreasing tail.
    need((F(49, 16)*(1+F(16, 3)))**10 < 3**27, "regular exponent")
    need(F(8, 3) < F(27, 10) and 2**47 < 3**30, "comparison")


def main():
    constants()
    for e in range(2, 6):
        count, cost = check(e, TABLES[e])
        print("e", e, "cases", count, "cost below", cost, "/ 1000000")
    broken = deepcopy(TABLES[2])
    broken[0][1] = 9000
    for data, flag, why in [(broken, True, "not positive definite"),
                            (TABLES[2], False, "ambiguous first encoding")]:
        try:
            check(2, data, flag)
        except ValueError as err:
            need(str(err) == why, "unexpected rejection")
        else:
            raise ValueError("failed to detect invalid weights")
    print("PASS P1100 prime powers / two controls rejected")


if __name__ == "__main__":
    main()
