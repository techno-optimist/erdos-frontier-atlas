"""Finite checks for conditioning in local.md. No logarithms or asymptotics."""
from fractions import Fraction as Q
from itertools import product
import json


def require(ok, why):
    if not ok:
        raise ArithmeticError(why)


def test(parent, lam):
    n = len(parent)
    t, D, d = [[None]*n for _ in range(3)]
    for v in reversed(range(n)):
        odds, gap = lam, Q(1)
        for w, u in enumerate(parent):
            if u == v:
                odds *= 1-t[w]
                gap -= t[w]*D[w]
        t[v], D[v] = odds/(1+odds), gap
        d[v] = t[v]*(1-t[v])*gap**2

    # Count sets by their actual states, clearing the common denominator.
    outcomes = []
    for bits in product((0, 1), repeat=n):
        if any(bits[v] and u >= 0 and bits[u] for v, u in enumerate(parent)):
            continue
        j = sum(bits)
        weight = lam.numerator**j * lam.denominator**(n-j)
        outcomes.append((bits, j, weight))

    states = defects = 0
    for marked in product((0, 1), repeat=n):
        if any(marked[v] and u >= 0 and not marked[u]
               for v, u in enumerate(parent)):
            continue
        groups = {}
        for bits, j, weight in outcomes:
            fixed = tuple(x if keep else None for x, keep in zip(bits, marked))
            total = groups.setdefault(fixed, [0, 0, 0])
            total[0] += weight
            total[1] += weight*j
            total[2] += weight*j*j
        for fixed, (z, m, s) in groups.items():
            x, variance, damaged = [], Q(0), Q(0)
            for v, u in enumerate(parent):
                if marked[v]:
                    x.append(fixed[v])
                else:
                    free = 1 if u < 0 else 1-x[u]
                    x.append(free*t[v])
                    variance += free*d[v]
                    damaged += d[v]  # Deliberately ignore forced vacancies.
            require(sum(x)*z == m, 'conditional mean')
            require(variance*z*z == z*s-m*m, 'conditional variance')
            defects += damaged != variance
            states += 1
    return states, defects


def main():
    p = Q('0.44721359')
    a, b = Q(9796, 625), Q('15.67367')
    require(5*p*p < 1 and p/(1-p)**6 > b > a, 'critical activity')
    require(Q('0.841')**2 * (b/(1+b))/(a/(1+a)) > Q('0.8410001')**2,
            'interpolation')
    arrays = states = defects = 0
    # Every rooted forest has a labelling with parents before children.
    for n in range(1, 6):
        for parent in product(*(range(-1, i) for i in range(n))):
            arrays += 1
            for lam in (Q(1, 4), Q(1), a):
                checks, broken = test(parent, lam)
                states += checks
                defects += broken
    require(defects > 0, 'damaged variance undetected')
    print(json.dumps({'parent_arrays': arrays, 'activities': 3, 'states': states,
                      'damaged_variance_failures': defects}))


if __name__ == '__main__':
    main()
