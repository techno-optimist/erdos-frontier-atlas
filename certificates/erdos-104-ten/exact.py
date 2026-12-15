"""Exact linear reduction of rich unit-circle incidence templates.
No floating-point arithmetic. Triple and center ids are zero-based. Signed
vector labels are one-based. The prefilter follows fransys-code,
https://github.com/fransys-code/unit-circles-nine-points/blob/main/PROOF.md
sections 2.1, 2.3, CC BY 4.0. This is an independent implementation.
"""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement, product
from math import gcd


def neg(v):
    return tuple(-x for x in v)


def add(v,w):
    return tuple(x+y for x,y in zip(v,w))


def sub(v,w):
    return tuple(x-y for x,y in zip(v,w))


def canonical(v):
    return max(v,neg(v))


def direction(v):
    g = gcd(*v)
    return tuple(x//g for x in canonical(v)) if g else v


def eliminate(X,relation):
    """Restrict integer linear forms to the zero locus of relation.
    A uniform nonzero scaling of all forms is absorbed by the free variables.
    """
    if not any(relation):
        return X
    k = next(i for i,t in enumerate(relation) if t)
    pivot = relation[k]
    new = [tuple(pivot*x-v[k]*t for i,(x,t) in enumerate(zip(v,relation)) if i!=k)
           for v in X]
    g = gcd(*(gcd(*v) for v in new))
    if g>1:
        new = [tuple(x//g for x in v) for v in new]
    return new


def initial(T):
    """Fix point 0 at the origin and impose all incidence rhombi."""
    n = 1+max(max(t) for t in T)
    N = n+len(T)
    X = [tuple(int(i==j) for j in range(1,N)) for i in range(N)]
    pairs = {}
    for a,t in enumerate(T,n):
        for i,j in combinations(sorted(t),2):
            if (i,j) in pairs:
                b = pairs[i,j]
                X = eliminate(X,sub(add(X[i],X[j]),add(X[a],X[b])))
            pairs[i,j] = a
    return X


def reduce_frame(T,X):
    """Return forms for symbols, unit vectors and forbidden zero directions.
    A realisation must factor through this frame, or None certifies a conflict.
    """
    n = 1+max(max(t) for t in T)
    V = range(len(X))
    pairs = list(combinations(V,2))
    while True:
        W = sorted({canonical(sub(X[i],X[a])) for a,t in enumerate(T,n) for i in t})
        unit_dirs = {direction(v) for v in W}
        if not any(W[0]) or len(unit_dirs)<len(W):
            return None
        unit = set(W)
        forbidden = set(unit_dirs)
        distinct = set()
        neighbors = [set() for i in V]
        for i,j in pairs:
            d = sub(X[i],X[j])
            if (i<n)==(j<n):
                if not any(d):
                    return None
                forbidden.add(direction(d))
                distinct.add((i,j))
            elif direction(d) in unit_dirs:
                distinct.add((i,j))
            if canonical(d) in unit:
                neighbors[i].add(j)
                neighbors[j].add(i)
        equations = []
        for i,j in sorted(distinct):
            for a,b in combinations(sorted(neighbors[i]&neighbors[j]),2):
                if (a,b) in distinct and add(X[i],X[j])!=add(X[a],X[b]):
                    equations.append((i,j,a,b))
        if not equations:
            return X,W,forbidden
        for i,j,a,b in equations:
            X = eliminate(X,sub(add(X[i],X[j]),add(X[a],X[b])))


def signed(W,i):
    return W[i-1] if i>0 else neg(W[-i-1])


def relations(W,k):
    """Zero sums of 2*k unit vectors, omitting formal cancelling pairs.
    Only some such sums are needed. Find them by equal k-term signed sums.
    """
    lookup = defaultdict(list)
    result = set()
    for labels in combinations_with_replacement(range(1,len(W)+1),k):
        for s in product((1,-1),repeat=k):
            ids = tuple(i*t for i,t in zip(labels,s))
            if any(-i in ids for i in ids):
                continue
            h = tuple(map(sum,zip(*(signed(W,i) for i in ids))))
            for old in lookup[h]:
                r = tuple(sorted((*ids,*neg(old)),key=abs))
                if all(-i not in r for i in r):
                    result.add(canonical(r))
            lookup[h].append(ids)
    return sorted(result)


def prohibited(W,D):
    """Pairs of signed labels whose sum is known nonzero."""
    return {(i,j) for i in range(-len(W),len(W)+1) if i
            for j in range(-len(W),len(W)+1) if j
            if direction(add(signed(W,i),signed(W,j))) in D}


def partitions(row,blocked):
    """All possible pair cancellations, ignoring cross-pair compatibility."""
    if not row:
        yield ()
        return
    for k in range(1,len(row)):
        pair = (row[0],row[k])
        if pair in blocked:
            continue
        for rest in partitions(row[1:k]+row[k+1:],blocked):
            yield (pair,)+rest


def impose(X,W,partition):
    Y = X+W
    for i,j in partition:
        V = Y[len(X):]
        Y = eliminate(Y,add(signed(V,i),signed(V,j)))
    Y = Y[:len(X)]
    if len(Y[0]) >= len(X[0]):
        raise ValueError("nonreducing pairing branch")
    return Y


def branches(T,X=None):
    """Enumerate every possible frame after enforcing all four-term sums."""
    if X is None:
        X = initial(T)
    frame = reduce_frame(T,X)
    if frame is None:
        return
    X,W,D = frame
    blocked = prohibited(W,D)
    rows = relations(W,2)
    if not rows:
        yield frame
        return
    choices = min((list(partitions(row,blocked)) for row in rows),key=len)
    for p in choices:
        yield from branches(T,impose(X,W,p))


def safe_rows(W,D):
    blocked = prohibited(W,D)
    return [r for r in relations(W,3) if not any(partitions(r,blocked))]
