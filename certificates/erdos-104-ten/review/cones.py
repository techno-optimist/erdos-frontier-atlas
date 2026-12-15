"""Rational reconstruction of each of the 481 exceptional-order leaves.

A valid supplied leaf has precisely one dependence, with full support,
when reduced modulo the vertical coordinate of the first ray.
"""
from fractions import Fraction as F
from itertools import combinations


def polar(t):
    d = t*t+(1-t)*(1-t)
    return ((1-2*t)/d, 2*t*(1-t)/d)


def dot(a,b):
    return sum(u*v for u,v in zip(a,b))


def proj(p,v):
    return [a*b for a in p for b in v]


def minus(u,v):
    return [a-b for a,b in zip(u,v)]


def plus(u,v):
    return [a+b for a,b in zip(u,v)]


def tangent(p):
    return (-p[1],p[0])


def times(q,v):
    return [q*t for t in v]


def certificate(cols, axis):
    """Solve the transposed homogeneous system by rational Gauss-Jordan."""
    j = next(i for i,x in enumerate(axis) if x)
    cols = [minus(u,times(F(u[j],axis[j]),axis)) for u in cols]
    k = len(cols)
    vv = [list(q) for q in zip(*cols)]
    used,free = [],[]
    for i in range(k):
        j = len(used)
        p = next((t for t in range(j,len(vv)) if vv[t][i]),None)
        if p is None:
            free.append(i)
            continue
        vv[p],vv[j] = vv[j],vv[p]
        vv[j] = times(F(1,vv[j][i]),vv[j])
        for t in range(len(vv)):
            if t!=j and vv[t][i]:
                vv[t] = minus(vv[t],times(vv[t][i],vv[j]))
        used.append(i)
    assert len(free)==1
    z = [0]*k
    z[free[0]] = 1
    for t,i in enumerate(used):
        z[i] = -vv[t][free[0]]
    assert min(z)>0
    assert all(dot(v,z)==0 for v in zip(*cols))


def verify(tree, order, formal, strict):
    """The order weakly increases over the closed upper semicircle."""
    n = len(order)
    seq = order+(-order[0],)
    V = [formal(i) for i in seq]
    px,py = (1,0),(0,1)
    one,axis = proj(px,V[0]),proj(py,V[0])
    strictslots = {n+1+i for i,(u,v) in enumerate(zip(seq,seq[1:])) if (u,v) in strict}
    base = [proj(py,v) for v in V]+[proj(px,minus(v,t)) for v,t in zip(V,V[1:])]
    for k in range(1,8):
        p = polar(F(k,8))
        base += [minus(one,proj(p,v)) for v in V]
    pairs = [(a,b) for a,b in combinations(range(n+1),2) if b-a==1 or a==0 or b==n]

    def row(i,low,high):
        if i<len(base):
            return base[i]
        k = i-len(base)
        if k<6*(n+1):
            kind,j = divmod(k,n+1)
            u = V[j]
            a,b = polar(low[j]),polar(high[j])
            if kind==0:
                return minus(proj(plus(a,b),u),times(1+dot(a,b),one))
            if kind in (1,2,3):
                r = [a,b,polar((low[j]+high[j])/2)][kind-1]
                return minus(one,proj(r,u))
            if kind==4:
                return proj(tangent(a),u)
            return times(-1,proj(tangent(b),u))
        upper,j = divmod(k-6*(n+1),len(pairs))
        assert upper in (0,1)
        a,b = pairs[j]
        z = high if upper else low
        u = plus(polar(z[a]),polar(z[b]))
        return proj(u,minus(V[b],V[a]) if upper else minus(V[a],V[b]))

    lines = iter(tree.read_text().splitlines())

    def walk(low,high):
        r = list(map(int,next(lines).split()))
        assert all(a<=b for a,b in zip(low,high))
        assert low==sorted(low) and high==sorted(high)
        if r[0]==-1:
            assert min(r[1:])>=0 and strictslots.intersection(r[1:])
            certificate([row(t,low,high) for t in r[1:]],axis)
            return 1
        assert len(r)==1 and 0<r[0]<n and low[r[0]]<high[r[0]]
        j = r[0]
        t = (low[j]+high[j])/2
        left = [min(a,t) for a in high[:j+1]]+high[j+1:]
        right = low[:j]+[max(a,t) for a in low[j:]]
        return walk(low,left)+walk(right,high)

    assert walk([F(0)]*n+[F(1)],[F(0)]+[F(1)]*n)==481
    assert next(lines,None) is None
