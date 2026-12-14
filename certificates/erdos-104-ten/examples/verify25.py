"""Pure-Python rational existence certificate for 10 points and 25 unit circles.

The default matrix and triples extend fransys-code's 24-circle construction.
See the source field in witness25.json for attribution. No numerical software,
angle evaluations, or reference files are needed to check this certificate.
"""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def inverse(A):
    n = len(A)
    rows = [list(map(Q,row))+[Q(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        k = next((i for i in range(j,n) if rows[i][j]),None)
        require(k is not None,"singular derivative")
        rows[k],rows[j] = rows[j],rows[k]
        pivot = rows[j][j]
        rows[j] = [a/pivot for a in rows[j]]
        for i in range(n):
            if i!=j and rows[i][j]:
                t = rows[i][j]
                rows[i] = [a-t*b for a,b in zip(rows[i],rows[j])]
    return [r[n:] for r in rows]


def diff(a,b):
    return tuple(x-y for x,y in zip(a,b))


def l1(a):
    return sum(map(abs,a))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def coord(a,z):
    k = len(a)-1
    return a[0]+dot(a[1:],z[:k]),dot(a[1:],z[k:])


def forms(A,T):
    require(len(T)==25 and len(A)==35,"wrong count")
    require(all(len(t)==3 and len(set(t))==3 and all(type(i)==int and 0<=i<10 for i in t)
                for t in T),"invalid point labels")
    require(all(len(row)==10 and all(type(i)==int for i in row) for row in A),
            "invalid coefficient matrix")
    edges = set()
    for j,t in enumerate(T,10):
        for i in t:
            edges.add(max(diff(A[i],A[j]),diff(A[j],A[i])))
    require(len(edges)==19,"expected 19 signed unit directions up to sign")
    edges.remove((1,)+(0,)*9)   # fixed vector (1,0)
    return sorted(edges)


def evaluate(edges,z):
    F = []
    J = []
    for a in edges:
        x,y = coord(a,z)
        F.append(x*x+y*y-1)
        J.append([2*b*t for t in (x,y) for b in a[1:]])
    return F,J


def verify(data):
    A,T = data['matrix'],data['triples']
    edges = forms(A,T)
    z = [Q(t,data['denominator']) for t in data['numerators']]
    require(len(z)==18,"expected 18 variables")
    r = Q(data['radius'])
    require(r>0,"invalid box")
    F,J = evaluate(edges,z)
    B = inverse(J)
    M = max(map(l1,B))
    error = max(map(abs,F))
    C = max(l1(a[1:]) for a in edges)
    q = 4*M*C*C*r
    require(q<1 and M*error+q*r<r,"contraction failed")
    # x -> x - B F(x) contracts the closed sup-norm r-box into itself.
    # Bound the Euclidean change of each vector by twice its coordinate error.
    dp,dc = map(Q,data.get('separations',['17/100','1/10']))
    require(min(dp,dc)>0,"need positive separations")
    for group,lower in [(A[:10],dp), (A[10:],dc)]:
        for a,b in combinations(group,2):
            t = diff(a,b)
            x,y = coord(t,z)
            require(x*x+y*y>(lower+2*r*l1(t[1:]))**2,"two labels may coincide")
    # Optional stronger conclusion: all 175 unlisted incidences are absent.
    absent = 0
    for j,t in enumerate(T,10):
        for i in set(range(10))-set(t):
            d = diff(A[i],A[j])
            x,y = coord(d,z)
            margin = 2*r*l1(d[1:])
            require(margin<1 and (x*x+y*y<(1-margin)**2 or x*x+y*y>(1+margin)**2),
                    "unlisted incidence not separated")
            absent+=1
    print("PASS: 10 points, 25 distinct circles, 75 incidences,",absent,"nonincidences")
    print(f"Strict point separation > {dp}, center separation > {dc}")
    print("Box radius",r,"and maximum row coefficient sum",C)
    # Only these approximate log values use floats. All checks above are exact.
    print("Approximate inverse norm, residual, contraction factor",
          *(f'{float(a):.6g}' for a in (M,error,q)))
    return M,error,C,q


if __name__=='__main__':
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('witness25.json')
    verify(json.loads(path.read_text()))
