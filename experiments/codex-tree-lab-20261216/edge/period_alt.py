"""Alternate rational proof of the edge inequalities from period.md."""
from fractions import Fraction as Q
from pathlib import Path
from bisect import bisect_left
import json
import runpy


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def distance(y, period):
    # Perturb the period from its lower bound. The nearest multiple
    # at either period has index at most floor(y/a)+1.
    a, b = period
    j, z = divmod(y, a)
    r = min(z, a-z)
    err = (j+1)*(b-a)
    return max(Q(0), r-err), r+err


def low(f, g, u, v, period):
    d = distance(u, period)[0]
    return u*f + d*(g-f) + min(0, 2*f-g)*(v-u)


def high(f, g, u, v, period):
    d = distance(u, period)[1]
    return u*f + d*(g-f) + max(0, g)*(v-u)


def verify(table, logarithm):
    a = Q(9796, 625)
    q = a/(a+1)
    periods = (logarithm(1+q), logarithm(1+a))
    X = [q*i/32 for i in range(33)]
    require(len(table) == 4, 'rows')
    data = [[Q(x, 10**7) for x in row] for row in table]
    for row in data:
        require(len(row) == len(X) and row[0] >= 0, 'knots')
        jumps = [y-x for x, y in zip(row, row[1:])]
        require(jumps == sorted(jumps, reverse=True), 'slopes')
    require(all(b >= a >= d >= c for a,b,c,d in zip(*data)), 'order')

    def interpolate(row, x):
        j = max(1, bisect_left(X, x))
        return row[j] - (row[j]-row[j-1])*(X[j]-x)/(X[j]-X[j-1])

    def partition(b, i):
        other = 2*(1-b)
        f, g = data[2*b][i], data[2*b+1][i]
        def point(t):
            x = t*(1-X[i])
            return (x, interpolate(data[other], x), interpolate(data[other+1], x),
                    logarithm(1/(1-t)), logarithm(a*(1-t)/t) if t else None)

        stack = [(Q(0), q, point(Q(0)), point(q), 0)]
        done = 0
        while stack:
            l, r, left, right, depth = stack.pop()
            x, F, G, left_h, left_H = left
            _, A, B, right_h, right_H = right
            paid = high(f, g, left_h[0], right_h[1], periods[b])
            if not l:
                incoming = min(F,A)*right_H[0] if min(F,A) >= 0 else None
            else:
                incoming = min(low(u, v, right_H[0], left_H[1], periods[1-b])
                               for u, v in ((F,G),(A,B)))
            if incoming is not None and x + incoming - paid >= Q(841*b, 1000):
                done += 1
                continue
            require(depth < 36, ('failed', b, i, l, r))
            m = (l+r)/2
            mid = point(m)
            stack.append((m, r, mid, right, depth+1))
            stack.append((l, m, left, mid, depth+1))
        return done

    return [sum(partition(b, i) for i in range(33)) for b in (0,1)]


if __name__ == '__main__':
    root = Path(__file__).resolve().parent
    table = runpy.run_path(str(root/'period.py'))['TABLE']
    logarithm = runpy.run_path(str(root/'slope.py'))['log_pair']
    print(json.dumps({'alternate_intervals_by_gain': verify(table, logarithm)}))
