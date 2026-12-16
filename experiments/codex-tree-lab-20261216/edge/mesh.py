"""A second certificate of the cubic comparison with fixed intervals."""
from fractions import Fraction as R
from functools import lru_cache
import json


def require(ok):
    if not ok:
        raise ArithmeticError('fixed mesh failure')


def series(x):
    require(1 <= x <= 2)
    a, b = x.numerator-x.denominator, x.numerator
    return R(sum(10**12*a**k//(k*b**k) for k in range(1, 33)), 10**12)


@lru_cache(None)
def log(y):
    n = 0
    while y > 2:
        y /= 2
        n += 1
    lo = series(y)+n*series(R(2))
    return lo, lo+R(n+1, 10**9)


D, E = R(1, 25), R(1, 5)
L, U = R('15.6736'), R('15.6737')
p, q = R('0.44721359'), R('0.44721360')
require(5*p*p < 1 < 5*q*q)
require(L < p/(1-p)**6 < q/(1-q)**6 < U)
require(R('0.75') < L/(1+L) < U/(1+U) < R('0.941'))
require(7 < log(R(1600))[0] < log(R(1600))[1] < 8)
require(R(32, 10**12)+R(1, 2**32) < R(1, 10**9))
h, k = log(1/(1-p))[0], log(1/(1-q))[1]
require(R('0.5') < h < k < R('0.6'))
c, C = R('0.004249'), R('0.004250')
require(c*(5+1/p) < 2*(1-q)/q-1/(5*p*h)-1/h)
require(C*(5+1/q) > 2*(1-p)/p-1/(5*q*k)-1/k)

# Lowercase and uppercase endpoints for the linear and quadratic
# coefficients of f, then the lower endpoints for those of P.
a = 1-C*5*k+D*(5*h)**2
A = 1-c*5*h+D*(5*k)**2
b = c-10*D*k
B = C-10*D*h
u = 1-5*C*k-E*k*k
v = 5*c+2*E*h
require(B < 0 and b*b < 3*D*a)
for d in range(1, 5):
    linear = C*(5-d)+10*d*D*k+2*E*k
    require(linear**2 < 4*(D*d*d+E)*(25*D+E)*h*h)


def bound(l, r, curvature):
    x, y = log(1/(1-l))[0], log(1/(1-r))[1]
    m = log(max(R(1), L*(1-r)/r))[0]
    M = log(U*(1-l)/l)[1]
    high_f = A*M+B*m*m+D*M**3
    require(high_f > 0)
    if not curvature:
        return u*x+v*x*x-E*y**3-r*r*high_f
    low_f_prime = a+2*b*M+3*D*m*m
    require(low_f_prime > 0)
    low_P_derivs = u+2*v*x-3*E*y*y+2*v-6*E*y
    return (low_P_derivs-2*(1-l)**2*high_f
            +(3-2*r)*low_f_prime-2*B-6*D*M)


if __name__ == '__main__':
    # The real degree d=4.99 would violate the comparison at h_*.
    require(D*k/100 < c)
    ranges = [(10, 350), (350, 750), (750, 941)]
    for j, (start, stop) in enumerate(ranges):
        for i in range(start, stop):
            require(bound(R(i, 1000), R(i+1, 1000), j == 1) > 0)
    print(json.dumps({'fixed_intervals': sum(y-x for x, y in ranges),
                      'degree_cases': 4, 'fractional_degree_rejected': True}))
