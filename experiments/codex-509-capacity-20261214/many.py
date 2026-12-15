"""Exact checks for the disk partition example and moment coefficients."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, isqrt


def need(condition):
    if not condition:
        raise ArithmeticError("disk check failed")


def distance2(a, b):
    return sum((x-y)**2 for x,y in zip(a,b))


def center_candidates(points):
    for p,q in combinations(points, 2):
        yield tuple((x+y)/2 for x,y in zip(p,q))
    for p,q,r in combinations(points, 3):
        a,b = (x-y for x,y in zip(q,p))
        c,d = (x-y for x,y in zip(r,p))
        det = 2*(a*d-b*c)
        if det:
            u,v = a*a+b*b, c*c+d*d
            yield p[0]+(u*d-b*v)/det, p[1]+(a*v-u*c)/det


def radius2(points):
    return min(max(distance2(o, p) for p in points) for o in center_candidates(points))


def partitions(mask):
    if not mask:
        yield ()
        return
    i = mask & -mask
    subset = mask
    while subset:
        if subset & i:
            for rest in partitions(mask ^ subset):
                yield tuple(sorted((subset,)+rest))
        subset = (subset-1) & mask


def tied_optima():
    def point(x,y):
        return F(x),F(y)
    b=point("1.05","2.1")
    v=point(F(10488,9445), F(-10880,9445))
    L=[point(-200,0),point("-4.4",0)]
    U=[point(F(-40,769),F(2480,769)),point("-0.01","0.95"),
       tuple(x-y for x,y in zip(b,v))]
    V=[point("1.9",1),point("1.15","0.60"),tuple(x+y for x,y in zip(b,v))]
    reflect=lambda poly:[(x,-y) for x,y in poly]
    shapes = [L,U,V,reflect(U),reflect(V)]
    R={m:radius2([z for i,K in enumerate(shapes) if m & (1<<i) for z in K])
       for m in range(1,32)}
    proof={(1,6,24):(F("97.8"),F("1.6"),F("1.6")), (11,20):(F(100),F(1))}
    for family, costs in proof.items():
        need(all(R[m]==r*r for m,r in zip(family,costs)) and sum(costs)==101)
    families=list(partitions(31))
    need(len(set(families))==len(families)==52 and set(proof)<=set(families))
    scale=10**10
    def lower(m):
        return isqrt(int(R[m]*scale**2))
    gap,family=min((sum(map(lower,parts))-101*scale,parts)
                   for parts in families if parts not in proof)
    need(gap==519322392 and family==(1,30))
    print("52 partitions, two optima at 101, next gap at least",F(gap,scale))


def moment_weights():
    # Solve A'_j from zero initial data at s=1 for kappa=1.
    # Store coefficients in ascending powers of s.
    A=[[F(1)]]
    for j in range(1,41):
        p=[F(0)]*(j+1)
        for ell in range(1,j+1):
            for k,b in enumerate(A[j-ell]):
                p[k+ell]-=F(2*j,k+ell)*b
        p[0]=-sum(p)
        need(p[0]==comb(2*j,j))
        need(sum(A[t][0]*A[j-1-t][0] for t in range(j))==4**(j-1))
        need(sum(comb(j,k)*k*k for k in range(j+1))==j*(j+1)*F(2)**(j-2))
        A.append(p)
    x=F(1,3)
    need(1+x*(4-3*x)/(2*(1-x)**2)==F(17,8))
    need(17*F(22,7)/54 < 1)
    need(2*(1-F("0.21"))**3 < 1)
    need(F(1,4)-(F(2,27)+F(7,40)) == F(1,1080))
    need(F(7,4)*(1-F(7,32))>F(4,3))
    print("40 triangular recurrences, convolution and angular constants passed")


if __name__=="__main__":
    tied_optima()
    moment_weights()
