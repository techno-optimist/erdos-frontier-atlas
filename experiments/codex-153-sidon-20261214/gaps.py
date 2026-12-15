"""Rational checks for the short-gap transfer and singular Schur test."""
from fractions import Fraction as F
from math import isqrt

H = 512
SCALE = 10**12
LAMBDA_UP = F('4.442884')
MULT = F(239, 20)
WIDTHS = {3: (44, 11), 4: (52, 26, 6)}
TARGET = F('30.01')


def need(ok, name):
    if not ok:
        raise ArithmeticError(name)


def atan_inv(k, n):
    return sum(F((-1)**j, (2*j+1)*k**(2*j+1)) for j in range(n+1))


def A_lower(x):
    term = 4/(1+x)
    total = term
    for j in range(1, 20):
        term *= 4*j*x / ((4*j+1)*(1+x))
        total += term
    return total


def B_upper(x):
    # Fixed-point upper bounds for (1+x)^(-m).
    d, e = x.numerator, x.denominator
    p, total = SCALE, 0
    for m in range(1, 2049):
        p = (p*e+d+e-1)//(d+e)
        q = m*(4*m-1)
        total += (p+q-1)//q
    return F(total, SCALE) + F(p, 3*m*SCALE)


def power(x):
    # Lower bound on x^(3/4).
    y = x**3
    z = F(isqrt(isqrt(y.numerator*SCALE**4//y.denominator)), SCALE)
    need(z**4 <= y < (z+F(1, SCALE))**4, 'fourth root')
    return z


def primitive(x):
    y = min(F(1), max(F(0), x))
    z = F(4, 3)*(power(y)+1-power(1-y))-y
    return z-F(2, SCALE), z+F(2, SCALE)


def node(x):
    base = MULT*(sum(A_lower(z)-B_upper(z) for z in (x, 1-x))-LAMBDA_UP)
    base += (2*MULT-16)*F(5, 3)
    windows = []
    for h, widths in WIDTHS.items():
        for d in widths:
            radius = F(d, 64)
            windows.append(F(h, 2)*(primitive(x+radius)[0]-primitive(x-radius)[1]))
    return base, windows, primitive(x)


def operator_check():
    pi_lo = 16*atan_inv(5, 7)-4*atan_inv(239, 2)
    pi_up = 16*atan_inv(5, 8)-4*atan_inv(239, 3)
    need(F('4.44')**2 < 2*pi_lo**2 < 2*pi_up**2 < LAMBDA_UP**2, 'pi sqrt(2)')
    need(MULT*F(16, 9) < 22, 'curvature')
    need(H % 64 == 0, 'kinks on mesh')
    values = [node(F(j, H)) for j in range(H//2+1)]
    total = 0
    smallest = 100
    for (a, A, x), (b, B, y) in zip(values, values[1:]):
        lower = min(a, b)-F(22, 8*H*H)+sum(min(u, v) for u, v in zip(A, B))
        need(lower > 0, 'positive remainder')
        smallest = min(lower, smallest)
        ratio = (y[1]-x[0])/lower
        total += (SCALE*ratio.numerator)//ratio.denominator+1
    bound = F(SCALE, 2*total)
    need(bound > TARGET, 'Schur inequality')
    print('Pointwise remainder lower bound', float(smallest))
    print('Harmonic Schur lower bound', float(bound))


def envelope_check():
    need(MULT*2 > 16, 'constant term')
    width = sum(F((j+1)*d, 64) for widths in WIDTHS.values()
                for j, d in enumerate(widths))
    need(width == F(47, 16), 'window sum')
    # Analytic tail on [0,1/256]. The coefficient of 1/s is MULT.
    small = F('3.4557')
    need(MULT/2-(2*MULT-16) >= -2 and MULT-F(2, 256) > small**2, 'tail')
    size = 131072
    total = 0
    for j in range(size//256 + 1, size+1):
        s = F(j, size)
        q = MULT*(1/s+1/(2-s)-2)+16
        a, b = q.numerator, q.denominator
        k = (1+isqrt(1+4*a//b))//2
        need(k >= 4 and k*(k-1)*b <= a <= k*(k+1)*b, 'active integer')
        total += SCALE*(a+k*k*b)//(2*k*b)
    integral = 2*(small/8 + F(total, SCALE*size))
    need(integral > F('14.008'), 'integral inequality')
    need(4*F('14.008')-width-MULT*LAMBDA_UP > F('0.002'), 'density gain')
    need(MULT*F('4.44') > 53, 'stability constant')
    print('Integral lower bound', float(integral))


if __name__ == '__main__':
    operator_check()
    envelope_check()
