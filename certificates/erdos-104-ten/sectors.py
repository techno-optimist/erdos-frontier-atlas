"""Verify binary sector trees using rational arc endpoints and integer elimination."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import gcd

import sys as _sys, pathlib as _pathlib
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent))
from exact import signed, add, sub, neg


def need(value, msg):
    if not value:
        raise ValueError(msg)


def scale(k, a):
    return tuple(k*x for x in a)


@lru_cache(None)
def polar(t):
    """Homogeneous coordinates x,y,d of a rational point (x/d,y/d)."""
    b = t.numerator
    a = t.denominator - b
    return (a*a - b*b, 2*a*b, a*a + b*b)


def plus(p, q):
    x, y, d = p
    X, Y, D = q
    return x*D + X*d, y*D + Y*d, d*D


def times(p, v):
    x, y, _ = p
    return scale(x, v) + scale(y, v)


def perpendicular(p):
    x, y, d = p
    return -y, x, d


def primitive(v):
    g = gcd(*v)
    return tuple(x//g for x in v) if g > 1 else v


def positive_dependence(vectors, strict, axis):
    """Nonnegative linear dependence modulo the equality axis = 0."""
    j = next(t for t,x in enumerate(axis) if x)
    if axis[j] < 0:
        axis = neg(axis)
    basis = []
    for i, v in enumerate(vectors):
        v = primitive(sub(scale(axis[j], v), scale(v[j], axis)))
        coeff = tuple(int(t == i) for t in range(len(vectors)))
        for k, w, c in basis:
            if v[k]:
                u = primitive(sub(scale(w[k], v+coeff), scale(v[k], w+c)))
                v, coeff = u[:len(v)], u[len(v):]
        if not any(v):
            if min(coeff) >= 0 and any(a > 0 and b for a,b in zip(coeff, strict)):
                return True
            continue
        k = next(t for t,x in enumerate(v) if x)
        if v[k] < 0:
            v, coeff = neg(v), neg(coeff)
        basis.append((k,v,coeff))
    return False


class Sectors:
    """Partition sorted angles in [0,pi] after placing the first ray at (1,0)."""

    def __init__(self, W, blocked, order):
        n = self.n = len(W)
        ids = tuple(order) + (-order[0],)
        self.u = [signed(W,i) for i in ids]
        self.one = times((1,0,1), self.u[0])
        self.axis = times((0,1,1), self.u[0])
        self.strict = {n+1+i for i in range(n) if (ids[i],-ids[i+1]) in blocked}
        self.pairs = [(i,j) for i,j in combinations(range(n+1),2)
                      if j == i+1 or i == 0 or j == n]
        self.initial = ((Fraction(0),)*n + (Fraction(1),),
                        (Fraction(0),) + (Fraction(1),)*n)
        self.fixed = [times((0,1,1),v) for v in self.u]
        self.fixed += [times((1,0,1), sub(a,b)) for a,b in zip(self.u,self.u[1:])]
        for k in range(1,8):
            p = polar(Fraction(k,8))
            self.fixed += [sub(scale(p[2], self.one), times(p, v)) for v in self.u]

    def row(self, index, low, high):
        """A homogeneous functional with value >= 0 (strict where certified)."""
        if index < len(self.fixed):
            return self.fixed[index]
        i = index-len(self.fixed)
        m = self.n+1
        if i < 6*m:
            kind, j = divmod(i,m)
            v = self.u[j]
            a, b = polar(low[j]), polar(high[j])
            if kind == 0:
                # (a+b).v >= 1 + a.b on the short closed arc [a,b].
                r = plus(a,b)
                return sub(times(r,v), scale(r[2]+a[0]*b[0]+a[1]*b[1], self.one))
            if kind <= 3:
                p = a if kind == 1 else b if kind == 2 else polar((low[j]+high[j])/2)
                return sub(scale(p[2], self.one), times(p,v))
            if kind == 4:
                return times(perpendicular(a),v)
            return neg(times(perpendicular(b),v))
        upper,j = divmod(i-6*m,len(self.pairs))
        need(upper in (0,1), 'bad chord index')
        a,b = self.pairs[j]
        bounds = high if upper else low
        r = plus(polar(bounds[a]),polar(bounds[b]))
        v = times(r,sub(self.u[b],self.u[a]))
        return v if upper else neg(v)

    def leaf(self, indices, low, high):
        return positive_dependence([self.row(i,low,high) for i in indices],
                                   [i in self.strict for i in indices], self.axis)

    def split(self, low, high, j):
        need(0 < j < self.n and low[j] < high[j], 'improper split')
        mid = (low[j]+high[j])/2
        left = low, tuple(min(t,mid) if i <= j else t for i,t in enumerate(high))
        right = tuple(max(t,mid) if i >= j else t for i,t in enumerate(low)), high
        return left, right

    def replay(self, stream):
        """Preorder stream. A singleton splits, a negative prefix marks a leaf."""
        def walk(low, high):
            line = next(stream)
            if len(line) == 1 and line[0] > 0:
                return sum(walk(*child) for child in self.split(low,high,line[0]))
            need(len(line) >= 2 and line[0] == -1 and min(line[1:]) >= 0, 'bad leaf')
            need(self.leaf(line[1:], low, high), 'no positive dependence at leaf')
            return 1
        return walk(*self.initial)
