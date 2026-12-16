"""Second proof of the continuous inequalities. Read just the tables from edge.py."""
from fractions import Fraction as R
from functools import lru_cache
import json
from pathlib import Path
from runpy import run_path


def require(ok):
    if not ok:
        raise RuntimeError('verification failed')


def logarithm(y):
    """Lower bounds for log(y) on 1 <= y <= 2. Error below 10^(-11)."""
    require(1 <= y <= 2)
    a = y.numerator-y.denominator
    b = y.numerator
    return R(sum((10**13 * a**k)//(k*b**k) for k in range(1, 49)), 10**13)


LOG2 = logarithm(R(2))
require(2**47 > 10**13 and 49*10**11 < 10**13)


@lru_cache(None)
def log_pair(y):
    power = 0
    while y > 2:
        power += 1
        y /= 2
    lo = logarithm(y) + power*LOG2
    return lo, lo+R(power+1, 10**11)


def certify(lam, coeffs):
    q = R(lam, lam+1)
    goal = {1: R(591, 1250), 12: R(103, 125),
            R(125, 8): R(1677, 2000)}[lam]
    require(len(coeffs) == 2)
    a, b = tuple(tuple(R(v, 10**7) for v in row) for row in coeffs)
    require(all(u >= v for u, v in zip(a, b)) and b[0] >= 0)
    for row in a, b:
        require(len(row) == 17 and max(map(abs, row)) <= 1)
        slopes = [(y-x)*16/q for x, y in zip(row, row[1:])]
        require(max(map(abs, slopes)) <= 14)
        require(slopes == sorted(slopes, reverse=True))

    def value(row, x):
        # A concave interpolant is the minimum of its 16 extended lines.
        return min(row[j]+(x*16/q-j)*(row[j+1]-row[j]) for j in range(16))

    def verify(X, coeff, other, target):
        @lru_cache(None)
        def lower(t):
            h = log_pair(1/(1-t))
            H = log_pair(lam*(1-t)/t)
            u = value(other, (1-X)*t)
            return t*(1-X) + min(y*u for y in H)-max(y*coeff for y in h)

        def partition(l, r, depth):
            require(depth <= 48)
            if l > 0:
                B = 1/l**2 + 2/(1-r)**2 + 28*(1/l + 1/(1-r))
                if min(lower(l), lower(r)) - B*(r-l)**2/8 >= target:
                    return 1
            else:
                u = min(other[0], value(other, (1-X)*r))
                h = log_pair(1/(1-r))[1]
                H = log_pair(lam*(1-r)/r)[0]
                if u >= 0 and H*u-max(0, coeff)*h >= target:
                    return 1
            mid = (l+r)/2
            return partition(l, mid, depth+1) + partition(mid, r, depth+1)

        return partition(R(0), q, 0)

    count = 0
    for i in range(17):
        X = q*i/16
        count += verify(X, a[i], b, 0)
        count += verify(X, b[i], a, goal)
    return count


def reject_grid_point():
    # Earlier trial, activity 12, X=0, gain 0, t=0.787815. A single
    # strictly negative value refutes the entire trial table.
    t = R(787815, 10**6)
    r = t*16*13/12
    require(13 < r < 14)
    row0_at_zero = R(1543207, 10**7)
    row1_at_t = (-3686595*(14-r)-5196473*(r-13))/10**7
    h = log_pair(1/(1-t))[0]
    H = log_pair(12*(1-t)/t)[0]
    require(t + row1_at_t*H - row0_at_zero*h < -R(7, 10**7))


if __name__ == '__main__':
    tables = run_path(str(Path(__file__).with_name('edge.py')))['TABLES']
    reject_grid_point()
    counts = {lam: certify(lam, tables[lam][1]) for lam in (1, 12)}
    print(json.dumps({'second_proof_intervals': counts, 'bad_point_rejected': True}))
