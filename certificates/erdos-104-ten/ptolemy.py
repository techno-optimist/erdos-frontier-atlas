"""Check integer separators on all angle orders up to verified symmetries.

Read PROOF.md for the logarithmic product identities and positivity argument.
No logarithm, optimization or numerical threshold is used here.
"""
from collections import Counter
import gzip
from itertools import combinations
from math import gcd
from pathlib import Path

import sys as _sys, pathlib as _pathlib
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent))
from exact import add, sub, neg, partitions, prohibited, relations, signed
from sectors import Sectors, need
import affine

HERE = Path(__file__).resolve().parent
MAPS = [
    tuple(range(1,21)),
    (-18,2,3,4,5,14,-9,8,-7,-13,-20,12,-10,6,19,17,16,-1,15,-11),
    (-15,-3,-2,-4,-12,7,6,8,-14,-13,-16,-5,-10,-9,-1,-11,20,19,18,17),
    (-19,-3,-2,-4,-12,-9,14,8,-6,10,-17,-5,13,7,18,20,-11,15,-1,16)
]
EXTRA = [(11,-16,(2,-5,-13)), (17,20,(2,-5,10))]


def rank(rows):
    """Integer row elimination, for small matrices."""
    basis = []
    for v in rows:
        for j,w in basis:
            if v[j]:
                row = [w[j]*a - v[j]*b for a,b in zip(v,w)]
                g = gcd(*row) or 1
                v = tuple(t//g for t in row)
        if any(v):
            j = next(k for k,x in enumerate(v) if x)
            basis.append((j,v))
    return len(basis)


def mapped(f,i):
    return f[i-1] if i > 0 else -f[-i-1]


def verify_maps(W, blocked):
    d = rank(W)
    need(d == len(W[0]) == 10, 'unexpected rank')
    for f in MAPS:
        need(sorted(map(abs,f)) == list(range(1,len(W)+1)), 'bad signed permutation')
        need(rank([w+signed(W,i) for w,i in zip(W,f)]) == d, 'map changes linear relations')
        need({(mapped(f,i),mapped(f,j)) for i,j in blocked} == blocked,
             'map changes required inequalities')


def equivalents(seq):
    n = len(seq)
    for f in MAPS:
        a = tuple(mapped(f,t) for t in seq)
        a += neg(a)
        j = a.index(seq[0])
        for sign in (1,-1):
            yield tuple(a[(j+sign*i)%(2*n)] for i in range(n))


def close_pairs(W,D):
    rows = relations(W,3)
    need(len(rows) == 51, 'unexpected six-term system')
    blocked = prohibited(W,D)
    while True:
        old = len(blocked)
        for r in rows:
            if not any(partitions(r,blocked)):
                for a,b in combinations(r,2):
                    blocked.update([(a,b),(b,a),(-a,-b),(-b,-a)])
        if len(blocked) == old:
            break
    for r in rows:
        need(len(set(map(abs,r))) == 6, 'repeated index')
        need(all((a,b) in blocked for a,b in combinations(r,2)), 'possible cancellation')
        need(not any(map(sum,zip(*(signed(W,t) for t in r)))), 'bad sextuple')
    for d,f,r in EXTRA:
        x = tuple(map(sum,zip(*(signed(W,t) for t in r))))
        need(add(x,x) == sub(signed(W,f),signed(W,d)), 'bad midpoint')
        need(all((a,b) in blocked for a,b in combinations(r,2)), 'possible pair collision')
    return rows, blocked


def chord(i,j):
    """H(i,j) = H(j,i) = H(-i,-j). Equal or formally opposite labels never needed."""
    if abs(i) > abs(j):
        i,j = j,i
    need(abs(i) != abs(j), 'bad chord')
    return (i,j) if i > 0 else (-i,-j)


def combine(rows, weights):
    """Coefficients of H. Value of the resulting combination is -3*extra."""
    need(len(weights)==5*len(rows)+2, 'wrong number of multipliers')
    c = Counter()
    for k,r in enumerate(rows):
        # Multipliers on (sum at first term) - (sum at term j), j = 1..5.
        a = weights[5*k:5*k+5]
        degree = [sum(a)] + [-t for t in a]
        for i,j in combinations(range(6),2):
            c[chord(r[i],-r[j])] += degree[i]+degree[j]
    for t,(d,f,r) in zip(weights[-2:],EXTRA):
        c[chord(d,-f)] += 2*t
        for i,j in combinations(r,2):
            c[chord(i,-j)] -= t
    return c, sum(weights[-2:])


def verify_arcs(c, extra, blocked, seq):
    """Each arc (i,j] counts its internal unordered pairs once."""
    need(extra >= 0, 'wrong constant sign')
    strict = extra > 0
    n = len(seq)
    U = seq + neg(seq)
    gaps = [(U[j],-U[(j+1)%(2*n)]) in blocked for j in range(2*n)]
    for i in range(n):
        total = 0
        for j in range(i+2,i+n+1):
            total += sum(c[chord(U[k],U[j])] for k in range(i+1,j))
            need(total >= 0, 'negative arc')
            strict |= total > 0 and gaps[i] and gaps[j]
    need(strict, 'no forced positive term')


def check(frame, orders):
    _,W,D = frame
    rows,blocked = close_pairs(W,D)
    verify_maps(W,blocked)
    expected = set(range(1,len(W)+1))
    need(len(orders)==len(set(orders))==24984, 'wrong number of angle orders')
    need(all(len(s)==len(W) and set(map(abs,s))==expected for s in orders),
         'incomplete order')
    covered = set()
    with gzip.open(HERE/'multipliers.txt.gz','rt') as f:
        count = 0
        for line in f:
            i,*weights = map(int,line.split())
            need(0 <= i < len(orders), 'bad representative index')
            seq = orders[i]
            need(seq not in covered, 'repeated representative')
            c,extra = combine(rows,weights)
            verify_arcs(c,extra,blocked,seq)
            covered.update(equivalents(seq))
            count += 1
    need(count==3144, 'missing multipliers')
    print(count, 'logarithmic certificates cover', len(covered), 'orders')
    last = orders[78]
    need(set(orders)-covered == set(equivalents(last)), 'wrong exceptional class')
    c,m,k = affine.verify(last,W,rows,blocked)
    need((c,m,k)==(-2124123310778302508711129352,380,157),'unexpected AM-GM check')
    print('AM-GM certificate confirms the exceptional order independently of the tree')
    with (HERE/'tree.txt').open() as f:
        stream = (list(map(int,line.split())) for line in f)
        leaves = Sectors(W,blocked,last).replay(stream)
        need(next(stream,None) is None, 'trailing proof data')
    need(leaves==481, 'unexpected sector leaf count')
    covered.update(equivalents(last))
    need(covered==set(orders), 'missed order')
    print(leaves, 'rational sector leaves complete all', len(covered), 'orders')


if __name__ == '__main__':
    import json
    import sys
    from exact import branches
    records = Path(sys.argv[1]).read_text().splitlines()
    frame, = branches(json.loads(records[1249]))
    orders = [tuple(map(int,l.split()[1:])) for l in Path(sys.argv[2]).read_text().splitlines()]
    check(frame,orders)
