"""Finite checks for rooted-layouts.md. Python 3.9+, no dependencies."""

from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial


def check(ok):
    if not ok:
        raise ArithmeticError("layout calculation failed")


def injections():
    tests = 0
    for m in range(2, 11):
        for l in range(1, m+1):
            q = m-l
            for j in range(max(q, 1), 2*m+1):
                b = max(j, (5*m+3)//4)
                theta = F(m, b)
                if F(q, j) >= theta:
                    continue
                real = (theta-F(q, j))/l
                extra = theta/l
                check(j*real + (b-j)*extra == 1)
                z = l/(1-theta)
                check(1 + real*z == (1-F(q, j))/(1-theta))
                check(1 + extra*z == 1/(1-theta))

                @lru_cache(None)
                def assign(k, g, u):
                    if k == 0:
                        return F(1)
                    return ((g*real*assign(k-1, g-1, u) if g else 0)
                            + (u*extra*assign(k-1, g, u-1) if u else 0))

                for lp, qp in {(l, q), (l-1, q), (l, max(0, q-1))}:
                    exact = assign(lp, j-qp, b-j)
                    coeff = factorial(lp) * sum(
                        comb(j-qp, k)*real**k * comb(b-j, lp-k)*extra**(lp-k)
                        for k in range(lp+1))
                    bound = factorial(lp)*(1+real*z)**(j-qp)*(1+extra*z)**(b-j)/z**lp
                    check(0 < exact == coeff <= bound)
                    tests += 1
    print("injection bounds", tests)


def rates():
    # Use the factorial series, with a tail less than 1/20!.
    upper_e = sum(F(1, factorial(i)) for i in range(21)) + F(1, factorial(20))
    check((4 * upper_e / 3)**3 < F(2627, 1000)**4)
    print("base < 2627/1000")


if __name__ == "__main__":
    injections()
    rates()
