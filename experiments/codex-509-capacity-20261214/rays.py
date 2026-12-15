"""Exact finite checks around the ray estimates and the four-segment obstruction."""
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import isqrt, prod
from pathlib import Path
from runpy import run_path


def check(condition):
    if not condition:
        raise ArithmeticError("ray comparison check failed")


def fractional():
    indices = range(4)
    orders = list(permutations(indices))
    signs = [(-1)**sum(p[i] > p[j] for i, j in combinations(indices, 2))
             for p in orders]

    def det(columns):
        return sum(s*prod(columns[p[i]] >> i & 1 for i in indices)
                   for p, s in zip(orders, signs))

    seen = set()
    for cols in combinations(range(1, 16), 4):
        d = det(cols)
        if not d:
            continue
        x = [Q(det(cols[:i]+(15,)+cols[i+1:]), d) for i in indices]
        if min(x) < 0 or all(t.denominator == 1 for t in x):
            continue

        def rename(p):
            return tuple(sorted((''.join(sorted('ABCD'[p[i]] for i in indices
                                                 if m >> i & 1)), t)
                                for m, t in zip(cols, x) if t))

        seen.add(min(map(rename, orders)))

    labels = {' '.join(f'{name}={mass}' for name, mass in row) for row in seen}
    check(labels == {
        "A=1/2 ABC=1/2 BD=1/2 CD=1/2", "A=1 BC=1/2 BD=1/2 CD=1/2",
        "AB=1/3 AC=1/3 AD=1/3 BCD=2/3", "AB=1/2 ACD=1/2 BCD=1/2",
        "ABC=1/3 ABD=1/3 ACD=1/3 BCD=1/3"})

    many = run_path(str(Path(__file__).with_name("many.py")))
    segments = [[(-130, 0), (80, 0)], [(126, 2), (126, 32)],
                [(126, -2), (126, -32)], [(130, 0), (144, 0)]]
    squares = {m: many["radius2"]([(Q(x), Q(y)) for i, segment in enumerate(segments)
                                   if m >> i & 1 for x, y in segment])
               for m in range(1, 16)}
    parts = list(many["partitions"](15))
    check(len(set(parts)) == len(parts) == 15)
    check(squares[7] == 130**2 and squares[8] == 7**2)
    check(squares[1] == 105**2 and squares[10] == squares[12] == 337)
    check(min(sum(isqrt(int(squares[m]*10**12)) for m in pi)
              for pi in parts) == 137*10**6)
    costs = (1, 7, 10, 12)
    check(all(sum(m >> i & 1 for m in costs) == 2 for i in indices))
    check(240**2*337 < 4406**2)
    # Removing one half-price column should destroy feasibility.
    check(all(any(sum(m >> i & 1 for m in costs if m != missing) < 2
                  for i in indices) for missing in costs))
    print("5 fractional patterns, 15 partitions, 4 rejected deletions")


def scales():
    # The coefficients of U and of the competing logarithm in diameter.md.
    u = Q(2, 3)
    e = []
    for n in range(2, 251):
        e.append(Q(2, n*(n-1))-u)
        u *= Q(2*(n-1), 2*n+1)
    check(e[:3] == [Q(1, 3), Q(1, 15), Q(1, 70)] and max(e[3:]) < 0)
    check(sum(t*Q(1, 2)**i for i, t in enumerate(e[:3])) < Q(38, 100))
    # Concavity endpoints in (5), with root errors directed outwards.
    def low(x):
        return Q(isqrt(x*10**12 // 1), 10**6)
    for d in (Q(1, 4), Q(1, 2)):
        x, y = d*5/4, d/4
        check(Q(314, 100)*(low(x*(1-x))-low(y*(1-y))-Q(1, 10**6))+d*d/3 > Q(56, 100))
    # Loss of the factor 1-E/D in the adverse placement cannot be
    # justified by substituting I(c+d) for I(1-c). For c=d=1/4
    # the latter is pi*sqrt(3)/12, the former pi/4.
    # Squares of I(t)/pi at t=1/2 and t=3/4, from arccos(sqrt(t)).
    def value_squared(t, angle_over_pi):
        return 4*t*(1-t)*angle_over_pi**2
    check(value_squared(Q(1,2),Q(1,4)) > value_squared(Q(3,4),Q(1,6)))
    for d in [Q(1, 4), Q(1, 2)]:
        check((Q(56,100)-Q(38,100)*d*d)*(3+3*d) > 2)
    check(Q(55,16) > Q(184,100)**2)
    check(Q(38,100)/8 < Q(2,100)*Q(314,100))
    # In the two-contact proof the radial corner s=1, R=1 has
    # U(h) exactly equal to the radial kernel. Strictness there fails.
    for j in range(1, 130):
        h = Q(j, 7)
        a, b = (h+2)**2, h*h
        value = 1/(2*(h+2)*h) + (a+b-4)/(4*a*b)
        check(value == 1/(h*(h+2)))
    print("249 coefficients, both endpoints and 129 radial equality checks")


if __name__ == "__main__":
    fractional()
    scales()
