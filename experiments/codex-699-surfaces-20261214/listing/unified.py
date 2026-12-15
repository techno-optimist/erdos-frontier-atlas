"""Exact rational inequalities for a mixed-degree coefficient projection."""

from fractions import Fraction as Q
from functools import lru_cache
from math import comb


def check(flag, message):
    if not flag:
        raise ArithmeticError(message)


@lru_cache(None)
def basis(D, I, h, ratio):
    """Return an independent set of Taylor rows over F_65537."""
    prime = 65537
    cols = [(a, i) for i in range(I+1) for a in range((D if i < I else h)+1)]
    N = len(cols)
    pivots = {}
    rows = []
    for _, j, k in sorted((ratio*k+j, j, k)
                          for k in range(I+1) for j in range(3*D+I-k+1)):
        row = [comb(i, k)*comb(3*a+i-k, j) % prime if i >= k else 0
               for a, i in cols]
        for t in range(N):
            x = row[t]
            if not x:
                continue
            if t in pivots:
                row[t:] = [(a-x*b) % prime for a, b in zip(row[t:], pivots[t])]
            else:
                inv = pow(x, -1, prime)
                pivots[t] = [(a*inv) % prime for a in row[t:]]
                rows.append((j, k))
                break
        if len(rows) == N:
            return rows
    raise ArithmeticError("rank")


def scales(x, u, delta):
    alpha = 1-x-u-delta
    chi = 1+x-delta
    beta = 1-3*x-u-3*delta
    sigma = beta-u
    return alpha, beta, sigma, chi


def exponent(D, I, x, u, delta, p):
    alpha, beta, sigma, chi = scales(x, u, delta)
    N = (D+1)*(I+1)
    low = sorted(j*p+k*chi for k in range(I+1) for j in range(3*D+I-k+1))[:N]
    return N*(D*beta+I*alpha)/2-sum(low)


def weight(rows, p, chi):
    return [p*j+chi*k for j, k in rows]


def candidates(D, I, x0, u0, p):
    ratio = Q(1+x0, p)
    L = 1-3*x0-u0-p
    corners = [(x0, u0, Q(0)), (x0+2*L/5, u0-L/5, Q(0)),
               (x0, u0+L, Q(0)), (x0, u0, L/3)]
    for idx, (x, u, delta) in enumerate(corners):
        alpha, beta, sigma, chi = scales(x, u, delta)
        V = exponent(D, I, x, u, delta, p)
        yield V, idx, 0, 0, 0
        for J in range(1, I+1):
            for m in range(D+1):
                d, i = D-m, I-J
                rank = (d+1)*(i+1)
                C = sum(weight(basis(d, i, d, ratio), p, chi))
                M = rank*(d*beta+i*alpha)/2-C
                for h in range(m+1):
                    W = max(weight(basis(m, J, h, ratio), p, chi))
                    Lm = J*alpha+(m-h)*u+h*sigma-W
                    yield V-M-rank*Lm, idx, m, J, h


def test(D, I, x, u, p, target, verbose=True):
    alpha, beta, sigma, chi = scales(x, u, 0)
    check(x >= Q(1, 5) and 0 < u < p < x and beta > p, "input")
    check(max(sigma, 1-3*x-p) < p and chi > 0 and alpha > 0, "corner")
    check(x/(1+x) < target, "target")
    small = u+(1-Q(13, 8)*x-Q(1141, 480)*u)/Q("5.9")+max(x, sigma)/5
    check(small+Q(".00002") < x, "small branch")
    all_bounds = list(candidates(D, I, x, u, p))
    check(len(all_bounds) == 4*(1+I*(D+1)*(D+2)//2), "case count")
    if verbose:
        print("Degrees", D, I, "small", small, "power", x/(1+x))
        for i in range(4):
            print("Vertex", i, max((v, m, j, h) for v, ix, m, j, h in all_bounds if ix == i))
    check(max(all_bounds)[0] < 0, "projection margin")


def check_minors(D, I, ratio):
    """Recompute all chosen minors over the integers by fraction-free elimination."""
    count, largest = 0, 0
    for J in range(I+1):
        for m in range(D+1):
            for h in (range(m+1) if J else [m]):
                rows = basis(m, J, h, ratio)
                cols = [(b, i) for b in range(m+1) for i in range(J+1)
                        if i < J or b <= h]
                a = [[comb(i, k)*comb(3*b+i-k, j) if i >= k else 0
                      for b, i in cols] for j, k in rows]
                n = len(a)
                check(n == J*(m+1)+h+1 == len(cols), "square")
                denom = 1
                for k in range(n-1):
                    r = next(j for j in range(k, n) if a[j][k])
                    a[k], a[r] = a[r], a[k]
                    f = a[k][k]
                    for v in a[k+1:]:
                        t = v[k]
                        for i in range(k+1, n):
                            v[i], rem = divmod(f*v[i]-t*a[k][i], denom)
                            check(not rem, "integer division")
                        v[k] = 0
                    denom = f
                det = abs(a[-1][-1])
                check(det % 65537, "vanishing minor")
                largest = max(largest, det)
                count += 1
    print("Exact minors", count, "maximum bit length", largest.bit_length())


if __name__ == "__main__":
    check(all(65537 % d for d in range(2, 257)), "prime")
    test(10, 4, Q(".209"), Q(".0923"), Q(".2089"), Q(9, 52))
    check_minors(10, 4, Q(12090, 2089))
    try:
        test(10, 4, Q(".209"), Q(".0923"), Q(".205"), Q(9, 52), False)
    except ArithmeticError as err:
        check(str(err) == "projection margin", "wrong rejection")
        print("Rejected shorter partition exponent")
    else:
        raise ArithmeticError("damaged exponent survived")
