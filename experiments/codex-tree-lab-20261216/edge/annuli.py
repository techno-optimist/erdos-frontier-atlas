"""Rational chord test for the four rows of period.py. See annuli.md."""
from fractions import Fraction as R
from functools import lru_cache
import json
from pathlib import Path
from runpy import run_path


LAM = R(9796, 625)
Q = LAM / (1 + LAM)
GOAL = R(841014, 10**6)
SCALE = 10**16


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def rows_from_file():
    table = run_path(str(Path(__file__).with_name('period.py')))['TABLE']
    require(len(table) == 4, 'four rows')
    for row in table:
        require(len(row) == 33 and all(type(v) is int for v in row), 'knots')
        require(row[0] >= 0, 'root sign')
        require(all(2*y >= x+z for x, y, z in zip(row, row[1:], row[2:])),
                'concavity')
    require(all(g >= f >= G >= F for f, g, F, G in zip(*table)), 'order')
    return [[R(v, 10**7) for v in row] for row in table]


def coefficients(rows, b, x):
    k = 32*x/Q
    require(0 <= k <= 32, 'interpolation range')
    j = min(31, k // 1)
    return tuple(row[j] + (k-j)*(row[j+1]-row[j])
                 for row in rows[2*b:2*b+2])


def mercator(y):
    # Floor signed terms of the alternating expansion, including negative ones.
    require(1 <= y <= R(4, 3), 'reduced argument')
    v, w = y.numerator - y.denominator, y.denominator
    return sum((-(-v)**k*SCALE) // (k*w**k) for k in range(1, 33))


@lru_cache(None)
def log_bounds(y):
    require(y >= 1, 'logarithm domain')
    j = 0
    while 3*y > 4:
        y *= R(3, 4)
        j += 1
    lo = mercator(y) + j*mercator(R(4, 3))
    return R(lo, SCALE), R(lo + 33*(j+1), SCALE)


def distance(interval, period):
    lo, hi = interval
    a, A = period
    rem = lo % a
    d = min(rem, a-rem)
    error = hi-lo + (hi//a+1)*(A-a)
    return max(0, d-error), d+error


def same_piece(lo, hi, period, shift):
    a, A = period
    return (lo/A+shift)//1 == (hi/a+shift)//1


def lipschitz(f, g):
    return max(abs(g), abs(2*f-g))


def partition(rows, periods, b, i):
    X = i*Q/32
    f, g = coefficients(rows, b, X)
    paid, received = periods[b], periods[1-b]

    def endpoint(t):
        x = t*(1-X)
        F, G = coefficients(rows, 1-b, x)
        h = log_bounds(1/(1-t))
        H = log_bounds(LAM*(1-t)/t)
        J = x + min(y*F for y in H) - max(y*f for y in h)
        J += (G-F)*distance(H, received)[0] - (g-f)*distance(h, paid)[1]
        return F, G, h, H, J

    def passes(l, r, left, right):
        B, D, h1, H1, J1 = right
        if not l:
            z = min(rows[2*(1-b)][0], B)
            return z >= 0 and z*H1[0] - max(g, 0)*h1[1] >= b*GOAL
        A, C, h0, H0, J0 = left
        dh, dH = h1[1]-h0[0], H0[1]-H1[0]
        m = 1/(1-r)**2
        M = max(1/l**2, m)
        # Curvature of the two logs, then the mixed difference.
        error = (r-l)**2/8 * (m*lipschitz(f, g)
                               + M*max(lipschitz(A, C), lipschitz(B, D)))
        error += dH*(abs(B-A) + abs((D-B)-(C-A)))/4
        # Incoming distance is concave between multiples. The negative
        # outgoing distance is concave between successive half-integer multiples.
        if not same_piece(H1[0], H0[1], received, 0):
            error += dH*max(C-A, D-B)/2
        if not same_piece(h0[0], h1[1], paid, R(1, 2)):
            error += dh*(g-f)/2
        return min(J0, J1) - error >= b*GOAL

    count = deepest = 0
    stack = [(R(0), Q, None, endpoint(Q), 0)]
    while stack:
        l, r, left, right, depth = stack.pop()
        if passes(l, r, left, right):
            count += 1
            deepest = max(deepest, depth)
            continue
        require(depth < 32, ('unresolved', b, i, l, r))
        m = (l+r)/2
        mid = endpoint(m)
        stack.extend([(l, m, left, mid, depth+1), (m, r, mid, right, depth+1)])
    return count, deepest


def reject_larger_goal(rows):
    X = 20*Q/32
    t = LAM/(LAM+(1+Q)**4)
    x = t*(1-X)
    f, g = coefficients(rows, 1, X)
    F, _ = coefficients(rows, 0, x)
    # H = 4 L_0 and f = g, so both distance corrections vanish.
    ratio = LAM*(1-t)/t
    require(ratio == (1+Q)**4 and f == g, 'witness corrections')
    upper = x + max(y*F for y in log_bounds(ratio))
    upper -= min(y*f for y in log_bounds(1/(1-t)))
    require(upper < R('0.841015'), 'witness for larger goal')


def main():
    require(33*3**33 > SCALE, 'alternating tail')
    periods = log_bounds(1+Q), log_bounds(1+LAM)
    require(all(0 < a <= A for a, A in periods), 'period bounds')
    rows = rows_from_file()
    counts, depths = [], []
    for b in (0, 1):
        checks = [partition(rows, periods, b, i) for i in range(33)]
        counts.append(sum(n for n, _ in checks))
        depths.append(max(d for _, d in checks))
    reject_larger_goal(rows)
    p, l = R('0.44721359'), R('15.67367')
    require(5*p*p < 1 and p/(1-p)**6 > l > LAM, 'critical bracket')
    require(GOAL**2 * l/(1+l)/Q > R('0.8410141')**2, 'interpolation')
    print(json.dumps({'activity': str(LAM), 'goal': str(GOAL),
                      'intervals_by_gain': counts, 'depths_by_gain': depths,
                      'larger_goal_rejected': True}))


if __name__ == '__main__':
    main()
