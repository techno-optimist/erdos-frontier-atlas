"""Rational certificate for the two periodic corrections in period.md."""
from fractions import Fraction as R
from functools import lru_cache
from pathlib import Path
import runpy
import json

LAM = R('15.6736')
GAMMA = R(841,1000)
TABLE = (
    (
        1422481, 1690952, 1772203, 1835739, 1854571, 1866339,
        1854879, 1842222, 1829333, 1816438, 1803538, 1790633,
        1777723, 1759642, 1738316, 1716984, 1695648, 1670862,
        1572882, 1474898, 1376909, 1278915, 1180916, 1082911,
        984902, 876288, 767668, 659044, 550414, 441780,
        333140, 224496, 115846,
    ),
    (
        1422486, 1690952, 1772203, 1835739, 1854571, 1873398,
        1892221, 1911038, 1929850, 1919785, 1909715, 1899640,
        1889561, 1879476, 1869386, 1859291, 1771602, 1683909,
        1596211, 1495681, 1395146, 1294606, 1194061, 1093512,
        984902, 876288, 767668, 659044, 550414, 441780,
        333140, 224496, 115846,
    ),
    (
        8, -16778, -66231, -115689, -165153, -214621,
        -264095, -335194, -433301, -531413, -629529, -727651,
        -825778, -923909, -1022046, -1120188, -1218334, -1324217,
        -1495928, -1667645, -1842853, -2026018, -2212942, -2429594,
        -2696322, -3015962, -3469345, -3979923, -4515781, -5602586,
        -7054213, -8520522, -10000000,
    ),
    (
        39, -16778, -66231, -115689, -165153, -214621,
        -264095, -313573, -363057, -412545, -489579, -566617,
        -643661, -720709, -809111, -980808, -1152510, -1324217,
        -1495928, -1667645, -1842853, -2026018, -2212942, -2429594,
        -2696322, -3015962, -3469345, -3979923, -4515781, -5602586,
        -7054213, -8520522, -10000000,
    ),
)


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def check(logarithm, data, target, depth_limit=40):
    q = LAM/(1+LAM)
    need(len(data) == 4, 'table size')
    rows = [[R(y,10**7) for y in f] for f in data]
    for row in rows:
        need(len(row) == 33 and row[0] >= 0,'knots')
        need(all(2*b >= a+c for a,b,c in zip(row,row[1:],row[2:])),'concavity')
    need(all(u >= f >= v >= g for f,u,g,v in zip(*rows)),'ordering')
    periods = logarithm(1+q), logarithm(1+LAM)

    @lru_cache(4096)
    def bounds(t):
        h = logarithm(1/(1-t))
        H = logarithm(LAM*(1-t)/t) if t else None
        return h,H

    def dist_lo(u,v,period):
        # If any multiple is not excluded, use only nonnegativity.
        a,b = period
        m = u//b
        return max(0,min(u-m*b,(m+1)*a-v))

    def dist_hi(u,v,period):
        # Either chosen multiple gives a valid upper bound.
        a,b = period
        m = u//b
        return min(max(v-j*a,j*b-u) for j in (m,m+1))

    def test(i,b):
        X = q*i/32
        f,g,F,G = rows if b == 0 else rows[2:]+rows[:2]

        @lru_cache(None)
        def values(t):
            k = 32*t*(1-X)/q
            j = min(31,int(k))
            return tuple((j+1-k)*r[j]+(k-j)*r[j+1] for r in (F,G))

        def visit(l,r,depth):
            h0,H0 = bounds(l)
            h1,H1 = bounds(r)
            z,w = map(min,zip(values(l),values(r)))
            if l or z >= 0:
                lower = l*(1-X)
                lower += z*(H1[0] if z >= 0 else H0[1])
                if l and w > z:
                    lower += (w-z)*dist_lo(H1[0],H0[1],periods[1-b])
                upper = f[i]*(h1[1] if f[i] >= 0 else h0[0])
                if g[i] > f[i]:
                    upper += (g[i]-f[i])*dist_hi(h0[0],h1[1],periods[b])
                if lower-upper >= b*target:
                    return 1,depth
            need(depth < depth_limit, ('interval failed',b,i,l,r))
            mid = (l+r)/2
            c1,d1=visit(l,mid,depth+1)
            c2,d2=visit(mid,r,depth+1)
            return c1+c2,max(d1,d2)
        outcome = visit(R(0),q,0)
        values.cache_clear()
        return outcome

    cases = [(i,b) for i in range(33) for b in (0,1)]
    cases.remove((12,1))
    results = [test(*pair) for pair in [(12,1)]+cases]
    return sum(x for x,y in results),max(y for x,y in results)


if __name__=='__main__':
    log_bounds = runpy.run_path(str(Path(__file__).with_name('edge.py')))['log_bounds']
    count, depth = check(log_bounds, TABLE, GAMMA)
    # Damage a claim without changing concavity or knot order. At t=q,
    # X=6q/16, b=1 the proposed value 0.85 is already too large.
    q = LAM/(1+LAM)
    need(TABLE[2][12] < 0 and q*(1-12*q/32)
         -log_bounds(1+LAM)[1]*R(TABLE[2][12],10**7) < R('0.85'),
         'bad goal witness')
    try:
        check(log_bounds, TABLE, R('0.85'), depth_limit=24)
    except ArithmeticError as exc:
        need(exc.args[0][:3] == ('interval failed',1,12), 'wrong rejection')
    else:
        raise ArithmeticError('incorrect larger goal accepted')
    print(json.dumps({'activity': str(LAM), 'lower_bound': str(GAMMA),
                      'intervals': count, 'max_depth': depth, 'bad_goal_rejected': True}))
