"""Rational interval certificate for two hard-core mean lower bounds."""
from fractions import Fraction as Q
from functools import lru_cache
import json


# Each row gives values at the 17 knots i*q/16 in units of 10^(-7).
TABLES = {
    1: (Q('0.4728'), (
        [854428, 1780176, 1866560, 1952925, 2039270, 2105165,
         2171040, 2236895, 2287927, 2326099, 2364250, 2392279,
         2408751, 2415668, 2408955, 2392437, 2365577],
        [255, -32377, -158361, -284366, -512979, -755561,
         -1028520, -1310984, -1630363, -1964010, -2297676,
         -2640526, -2983397, -3326287, -4537503, -5748740, -10000000],
    )),
    12: (Q('0.824'), (
        [1543136, 1830762, 1905546, 1923107, 1925520, 1875552,
         1825564, 1747247, 1633297, 1501824, 1370332, 1238819,
         1107287, 899683, 692059, 459859, 0],
        [339341, 161234, -29640, -236679, -444262, -651866,
         -859490, -1067411, -1287144, -1621935, -1956746, -2434930,
         -2995970, -3686353, -5196670, -7598325, -10000000],
    )),
}
SCALE = 10**11


def need(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def partial(u, v):
    """Floor each term in 2*atanh((u-v)/(u+v)) for v<=u<=2v."""
    need(v <= u <= 2*v, 'range reduction')
    return sum((2*SCALE*(u-v)**k)//(k*(u+v)**k) for k in range(1, 24, 2))


LOG_TWO_LO = partial(2, 1)


def log_bounds(x):
    need(x >= 1, 'positive log')
    u, v = x.numerator, x.denominator
    s = (u//v).bit_length()-1
    lo = partial(u, v << s) + s*LOG_TWO_LO
    return Q(lo, SCALE), Q(lo + 13*(s+1), SCALE)


def check(activity, target, table):
    q = Q(activity, 1 + activity)
    funcs = [[Q(y, 10**7) for y in row] for row in table]
    for row in funcs:
        need(len(row) == 17 and row[0] >= 0, 'knots')
        need(all(2*y >= x+z for x,y,z in zip(row, row[1:], row[2:])),
             'concavity')
    need(all(x >= y for x,y in zip(*funcs)), 'order')
    need(2*SCALE*9 < 8*3**25, 'log tail')

    def value(b, x):
        k = 16*x/q
        j = min(15, int(k))
        f = funcs[b]
        return (j+1-k)*f[j] + (k-j)*f[j+1]

    @lru_cache(None)
    def logs(t):
        h = log_bounds(1/(1-t))
        H = log_bounds(activity*(1-t)/t) if t else None
        return h, H

    def verify(i, b, left, right, depth=0):
        # Enclose the entire t interval for a fixed parent knot.
        X = i*q/16
        x0, x1 = left*(1-X), right*(1-X)
        d = min(value(1-b, x0), value(1-b, x1))
        e = funcs[b][i]
        h0, H0 = logs(left)
        h1, H1 = logs(right)
        if d >= 0 or left > 0:
            lower = x0 + d*(H1[0] if d >= 0 else H0[1])
            lower -= e*(h1[1] if e >= 0 else h0[0])
            if lower >= b*target:
                return 1, depth
        need(depth < 40, ('unresolved', activity, i, b, left, right))
        mid = (left+right)/2
        j, r = verify(i, b, left, mid, depth+1)
        k, s = verify(i, b, mid, right, depth+1)
        return j+k, max(r, s)

    tests = [verify(i, b, Q(0), q) for i in range(17) for b in (0, 1)]
    return {'activity': activity, 'ratio_floor': str(target),
            'intervals': sum(n for n, _ in tests),
            'max_depth': max(d for _, d in tests)}


if __name__ == '__main__':
    for label, (goal, values) in TABLES.items():
        print(json.dumps(check(label, goal, values)))
