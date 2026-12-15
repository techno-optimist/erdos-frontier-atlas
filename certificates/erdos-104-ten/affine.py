"""Exact AM-GM certificate for order 78. All arithmetic is integral."""
import json
from collections import Counter
from itertools import combinations
from math import prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXTRAS = [((11, -16), (2, -5, -13)), ((17, 20), (2, -5, 10))]


def need(condition, reason):
    if not condition:
        raise ValueError(reason)


def key(i, j):
    if abs(i) > abs(j):
        i, j = j, i
    return (i, j) if i > 0 else (-i, -j)


def verify(order, W, rows, blocked, cert=None):
    """W are formal unit directions. The six-term rows are in canonical sorted order.
    blocked contains signed pairs known to have nonzero sum, closed under the rows.
    """
    if cert is None:
        cert = json.loads((HERE/'affine.json').read_text())
    n = len(W)
    seq = tuple(order)
    need(all(type(k) is int for k in cert['order']), 'order labels')
    need(seq == tuple(cert['order']) and sorted(map(abs, seq)) == list(range(1, n+1)), 'order')
    full = seq + tuple(-k for k in seq)
    pos = {k:i for i,k in enumerate(full)}
    eq = cert['equalities']
    q = cert['scale']
    need(type(q) is int and q > 0, 'scale')
    need(len(eq) == 5*len(rows)+2 and all(type(m) is int for m in eq), 'multipliers')
    allowed = {key(a,-b) for a,b in blocked}
    def zero(labels):
        vectors = [W[abs(t)-1] for t in labels]
        return all(sum(x if t>0 else -x for x,t in zip(col,labels)) == 0
                   for col in zip(*vectors))
    # H(a,b) denotes minus log base 2 of half the distance between a and b.
    coeff = Counter()
    constant = 0
    def add(a, b, m):
        if a == -b:
            return
        k = key(a,b)
        need(k in allowed, 'zero chord possible')
        coeff[k] += m

    for j,r in enumerate(rows):
        need(len(r)==len(set(map(abs,r)))==6 and zero(r), 'six-term relation')
        for k,t in enumerate(r[1:]):
            m = eq[5*j+k]
            for a,c in [(t,m),(r[0],-m)]:
                for b in r:
                    if a != b:
                        add(a,-b,c)
    for ((d,f),r),m in zip(EXTRAS,eq[-2:]):
        need(zero(r+r+(d,-f)), 'double-triple relation')
        for a,b in combinations(r,2):
            add(a,-b,-m)
        # The three nonzero factors just checked imply d+f is nonzero.
        allowed.add(key(d,-f))
        add(d,-f,2*m)
        constant += 3*m

    for m,labels,signs,weights,h in cert['cuts']:
        need(type(m) is int and m>=0, 'cut multiplier')
        need(len(labels)==len(signs)==len(set(map(abs,labels)))==6, 'affine support')
        need(all(type(t) is int and t in pos for t in labels) and
             all(type(s) is int and s in (-1,1) for s in signs), 'labels')
        need(sum(signs)==0 and zero([a*s for a,s in zip(labels,signs)]), 'affine relation')
        a,b,t,*others = labels
        left,right = sorted([pos[a],pos[b]])
        side = [s*(-1 if left<pos[u]<right else 1) for u,s in zip(labels[2:],signs[2:])]
        need(side[1:]==[-side[0]]*3, 'the indicated term must be alone')
        need(len(weights)==3 and all(type(w) is int and w>=0 for w in weights), 'weights')
        total = sum(weights)
        need(total>0 and type(h) is int and h>=0, 'AM-GM threshold')
        need(2**h * prod(w**(q*w) for w in weights if w) <= total**(q*total),
             'AM-GM bound too strong')
        for p in [a,b]:
            add(p,t,-3*q*m*total)
            for u,w in zip(others,weights):
                add(p,u,3*q*m*w)
        constant -= 3*h*m

    need(constant < 0, 'constant sign')
    sums = []
    for i in range(n):
        running = 0
        for j in range(i+2,i+n+1):
            running += sum(coeff[key(full[k],full[j])] for k in range(i+1,j))
            need(running<=0, 'positive arc coefficient')
            sums.append(running)
    return constant, len(sums), sum(c<0 for c in sums)
