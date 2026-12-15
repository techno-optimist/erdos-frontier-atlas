"""Integer and rational certificate of 25 distinct unit circles through ten points.

The first 24 triples come from fransys-code (CC BY 4.0),
https://github.com/fransys-code/unit-circles-nine-points/blob/main/data/config_10_points_24_circles.json
We appended (0,1,2), changed all geometric parameters and recomputed the frame.
"""
from fractions import Fraction as Q
from itertools import combinations
import sys as _sys, pathlib as _pathlib
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent))
from exact import initial, canonical, sub

TRIPLES = [
    (0,5,6), (0,7,8), (0,7,9), (0,8,9), (1,4,7), (1,4,9), (1,5,7),
    (1,5,8), (1,6,8), (1,6,9), (2,4,8), (2,4,9), (2,5,7), (2,5,9),
    (2,6,7), (2,6,8), (3,4,7), (3,4,8), (3,5,8), (3,5,9), (3,6,7),
    (3,6,9), (4,5,6), (7,8,9), (0,1,2)
]
CENTRE = [
    (-179834913679, -425190612934), (495746318543, -222761439756),
    (355941534390, -518949892300), (387285234000, -637761243737),
    (568487697026, -183765686618), (393191272132, -339980603086),
    (377624123358, -374240474814), (16459467732, -546179056556),
    (256541445636, -396552956381), (-85222415940, -322254947103)
]
RADIUS = Q(1,10**9)


def need(value, message):
    if not value:
        raise ValueError(message)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def norm(row):
    return sum(map(abs,row))


def inverse(rows):
    n = len(rows)
    a = [list(map(Q,row)) + [Q(i == j) for j in range(n)]
         for i,row in enumerate(rows)]
    for j in range(n):
        i = next((i for i in range(j,n) if a[i][j]), None)
        need(i is not None, 'singular Jacobian')
        a[i], a[j] = a[j], a[i]
        a[j] = [t/a[j][j] for t in a[j]]
        for k in range(n):
            if k != j and a[k][j]:
                a[k] = [u-a[k][j]*v for u,v in zip(a[k],a[j])]
    return [row[n:] for row in a]


def check(seed=CENTRE, triples=TRIPLES, verbose=True):
    need(len(triples)==25 and len(set(triples))==25, 'triple count')
    need(all(0<=a<b<c<10 for a,b,c in triples), 'triple labels')
    X = initial(triples)
    U = sorted({canonical(sub(X[i],X[j])) for j,r in enumerate(triples,10) for i in r})
    need(len(U)==19 and len(seed)==len(X[0])==10, 'unexpected frame')
    x,y = [[Q(z,10**12) for z in axis] for axis in zip(*seed)]
    coords = lambda u: (dot(u,x), dot(u,y))
    values = [coords(u) for u in U]
    F = [a*a+b*b-1 for a,b in values]
    J = [[2*a*t for t in u] + [2*b*t for t in u] for u,(a,b) in zip(U,values)]
    # Fix rotation by placing the first circle center on the horizontal axis.
    F.append(dot(X[10],y))
    J.append([0]*10 + list(X[10]))
    B = inverse(J)
    beta = max(abs(dot(row,F)) for row in B)
    kappa = max(map(norm,B))*4*max(map(norm,U))**2*RADIUS
    need(beta < RADIUS/100 and kappa < Q(1,100), 'contraction test failed')

    # Exact center-to-center and point-to-point separation, even allowing
    # twice the coordinate error in Euclidean norm.
    for part in [X[:10], X[10:]]:
        for a,b in combinations(part,2):
            u = sub(a,b)
            t = coords(u)
            need(dot(t,t) > (Q(1,10)+2*norm(u)*RADIUS)**2, 'collision')

    for j,r in enumerate(triples,10):
        for i in range(10):
            u = sub(X[i],X[j])
            if i in r:
                need(canonical(u) in U, 'uncovered incidence')
            else:
                t = coords(u)
                d = 2*norm(u)*RADIUS
                need(d < 1 and not (1-d)**2 <= dot(t,t) <= (1+d)**2,
                     'possible additional incidence')
    if verbose:
        print('25 circles, 10 points, 75 incidences, all distinct within each class')
        print('19 quadratics and a gauge, rational contraction verified')
        print('center correction < 1e-11, Lipschitz bound < 1/100, separation > 1/10')
    return [coords(v) for v in X]


if __name__ == '__main__':
    check()
