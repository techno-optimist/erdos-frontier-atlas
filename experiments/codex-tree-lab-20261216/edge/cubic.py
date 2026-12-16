"""Rational interval proof of the scalar inequality for the normality cutoff."""
from fractions import Fraction as Q
from functools import lru_cache
import json


def check(ok):
    if not ok:
        raise ArithmeticError('cutoff certificate')


class I:
    def __init__(self, low, high=None):
        if isinstance(low, I):
            self.lo, self.hi = low.lo, low.hi
        else:
            self.lo = Q(low)
            self.hi = self.lo if high is None else Q(high)
        check(self.lo <= self.hi)

    def __add__(self, y):
        y = I(y)
        return I(self.lo+y.lo, self.hi+y.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, y):
        return self + (-I(y))

    def __rsub__(self, y):
        return I(y) + (-self)

    def __mul__(self, y):
        y = I(y)
        p = (self.lo*y.lo, self.lo*y.hi, self.hi*y.lo, self.hi*y.hi)
        return I(min(p), max(p))

    __rmul__ = __mul__

    def __truediv__(self, y):
        y = I(y)
        check(y.lo > 0)
        return self * I(1/y.hi, 1/y.lo)

    def __rtruediv__(self, y):
        return I(y)/self

    def square(self):
        lo = 0 if self.lo <= 0 <= self.hi else min(self.lo**2, self.hi**2)
        return I(lo, max(self.lo**2, self.hi**2))


@lru_cache(None)
def part(y):
    check(1 <= y <= 2)
    z = (y-1)/(y+1)
    n = sum(2*z**k/k for k in range(1, 34, 2))
    return I(n, n + Q(9, 4)*Q(1, 3)**35)


@lru_cache(None)
def log_one(y):
    check(y >= 1)
    j = (y.numerator//y.denominator).bit_length()-1
    a = part(y/2**j) + j*part(Q(2))
    # Widen to keep denominators small after range reduction.
    return I(Q(a.lo*10**12//1, 10**12), Q(a.hi*10**12//1+1, 10**12))


def ln(y):
    return I(log_one(y.lo).lo, log_one(y.hi).hi)


p = I('0.44721359549', '0.44721359550')
check(5*p.lo**2 < 1 < 5*p.hi**2)
h0 = ln(1/(1-p))
H0 = 5*h0
base = p/(1-p)
lam = base*(1+base)*(1+base)*(1+base)*(1+base)*(1+base)
c = (2*(1-p)/p-1/(p*H0)-1/h0)/(5+1/p)
D, E = Q(1, 25), Q(1, 5)


def f(y):
    return y*(1+c*(y-H0)+D*(y-H0).square())


def outer(l, r):
    h = ln(1/(1-I(l, r)))
    Hmax = ln(lam*(1-l)/l)
    P = h*(1+5*c*(h-h0)-E*(h-h0).square())
    return (P-r*r*f(Hmax)).lo


def middle(l, r):
    t = I(l, r)
    h = ln(1/(1-t))
    H = ln(lam*(1-t)/t)
    first = 1+c*(2*H-H0)+D*(H-H0)*(3*H-H0)
    second = 2*c+D*(6*H-4*H0)
    slope = 1+5*c*(2*h-h0)-E*(h-h0)*(3*h-h0)
    curve = 10*c-E*(6*h-4*h0)
    return (slope+curve-2*(1-t).square()*f(H)+(3-2*t)*first-second).lo


def interval_test(method, l, r, depth=0):
    check(depth <= 20)
    if method(l, r) > 0:
        return 1
    mid = (l+r)/2
    return (interval_test(method, l, mid, depth+1)
            + interval_test(method, mid, r, depth+1))


def main():
    check(0 < c.lo <= c.hi < Q(1, 200))
    check(Q(1, 2) < h0.lo <= h0.hi < Q(3, 5))
    check(15 < lam.lo <= lam.hi < 16)
    check(Q(3, 4) < (lam/(1+lam)).lo <= (lam/(1+lam)).hi < Q('0.941'))
    check(7 < log_one(Q(1600)).lo < log_one(Q(1600)).hi < 8)
    # Strict positivity of f' on the full real line.
    A = 3*D
    B = 2*c-4*D*H0
    C = 1-c*H0+D*H0.square()
    check((4*A*C-B.square()).lo > 0)
    for d in range(1, 5):
        A = D*d*d+E
        B = c*(d-5)-2*d*D*H0-2*E*h0
        C = D*H0.square()+E*h0.square()
        check((4*A*C-B.square()).lo > 0)
    cuts = [Q(s) for s in ('0.01', '0.35', '0.75', '0.941')]
    counts = [interval_test(fn, l, r)
              for fn, l, r in zip((outer, middle, outer), cuts, cuts[1:])]
    print(json.dumps({'scalar_intervals': counts, 'degree_cases': 4}))


if __name__ == '__main__':
    main()
