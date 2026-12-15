"""Controls for deterministic curve listing and the shortlist schedule."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import factorial, prod
from runpy import run_path

helpers = run_path(str(Path(__file__).with_name("verify.py")))
lll, dot, check, rejects = (helpers[k] for k in ("lll", "dot", "check", "rejects"))


def schedule(cutoff=F(8, 35)):
    # The three vertices of x>=cutoff, u>=0, 3x+u<=1-cutoff.
    costs = []
    for x,u in [(cutoff, 0), (cutoff, 1-4*cutoff), ((1-cutoff)/3, 0)]:
        S = 1-3*x-2*u
        A = 1-x-u
        check(1-2*x-u <= 3*x, "ell scale")
        costs.append(u+A/8+max(x,S)/4)
    check(max(costs) <= cutoff, "cutoff too small")
    check(cutoff/(1+cutoff) == F(8,43), "reported power")
    print("Three deterministic vertex costs:", *costs)


def root(x, m):
    """Dyadic lower bound for the m-th root of a positive rational."""
    scale = 1 << 360
    a = int(x*scale**m)
    lo, hi = 0, 1 << (1+a.bit_length()//m)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**m <= a:
            lo = mid
        else:
            hi = mid
    return F(lo,scale)


def choose(r, j):
    return F(prod(r-t for t in range(j)), factorial(j))


def branch(m, sign, wrong=False):
    # y^m=x.  b is not an integer or an m-th power of a rational.
    # The actual integral point is off-center. Direct search checks the
    # final auxiliary equation against every integer x in this small part.
    k = 2
    n = k*m
    y = (1 << (36//m)) + 1
    b = y**m + F(1, 3)
    h, q, W = 2**34, 2**24, 2**37
    rho = F(2, q)
    Y = 1 << ((39+m-1)//m)  # sharper than the generic polynomial bound
    check(b > h and b+h < W and Y**m > 3*W, "analytic disk")
    cols = list(product(range(k), range(m)))
    M = [(3*W)**i*Y**j for i,j in cols]
    # Evaluate (b+h*T/q)^(i+j/m) by generalized binomial series.
    C = []
    for c,(i,j) in enumerate(cols):
        alpha = F(i*m+j, m)
        power = sign**j * root(b**(i*m+j), m)
        check(abs(power)**m <= b**(i*m+j) < (abs(power)+F(1, 2**360))**m,
              "algebraic enclosure")
        values = []
        for t in range(n):
            f = choose(alpha,t)*F(h, q)**t/b**t
            check(abs(f)/2**360 <= M[c]*rho**n, "rounding budget")
            values.append(power*f)
        values.extend(M[c]*rho**n*int(l == c) for l in range(n))
        C.append(values)
    # This small example can use an a posteriori length test.
    check(all(type(x) is F for col in C for x in col), "exact coordinates")
    reduced = lll(C)[0]
    check(4*n*(n+2)**2*dot(reduced, reduced) < 1, "short vector")
    coeff = [reduced[n+c]/(M[c]*rho**n) for c in range(n)]
    check(any(coeff) and all(x.denominator == 1 for x in coeff), "lattice vector")
    if wrong:
        coeff[0] += 1
    check([dot(row,coeff) for row in zip(*C)] == reduced, "rebuild column sum")
    # Substitute x=y^m. Distinct powers give a nonzero polynomial in y.
    answers = []
    for x in range(int(b)-h//q, int(b)+h//q+1):
        if abs(x-b) > F(h,2*q):
            continue
        a, high = 0, Y
        while high-a>1:
            mid = (a+high)//2
            if mid**m <= x:
                a = mid
            else:
                high = mid
        if a**m == x:
            z = a*sign
            check(dot(coeff,[x**i*z**j for i,j in cols]) == 0, "missing point")
            answers.append((x,z))
    check(answers == [(y**m,sign*y)], "test fiber")
    print("Taylor rows", 2*n, "by", n, "vanish at", answers[0])


if __name__ == "__main__":
    schedule()
    for degree, sgn in [(2,1), (2,-1), (3,1)]:
        branch(degree, sgn)
    rejects("wrong Taylor coefficients", branch, 2, 1, True)
    rejects("shorter direct search", schedule, F(8,36))
