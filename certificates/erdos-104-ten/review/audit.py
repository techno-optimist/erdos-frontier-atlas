"""Alternate exact replay for the ten-point upper proof. Python 3.9+, C++17."""
import argparse
from collections import Counter
from fractions import Fraction as F
import gzip
import hashlib
from itertools import combinations, product
import json
from math import prod
import os
from pathlib import Path
import subprocess
import sys
import tempfile

if not __debug__:
    raise RuntimeError('This audit requires Python assertions. Run without -O.')
sys.dont_write_bytecode = True
import pathlib as _pathlib
HERE = _pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import cones

CENSUS = 'b05660e36dd9ec5e1b68d7bb8275ddb8cd7b502ccee9126bf985df67111844a2'
ORDERS = '2da0ac20c703ad3300b5ccc2bf0f729892386d77b528e58aab2dc4f239db5c3e'
EXTRA = [(11,-16,(2,-5,-13)),(17,20,(2,-5,10))]


def compile_source(path, tmp):
    out = Path(tmp)/path.stem
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(path),'-o',str(out)],
                   check=True)
    return str(out)


def census(root, tmp):
    exe = compile_source(root/'census.cpp',tmp)
    data = subprocess.check_output([exe,'10','26','8','--pairs'],stderr=subprocess.PIPE)
    assert hashlib.sha256(data).hexdigest()==CENSUS
    return [json.loads(t) for t in data.splitlines()]


def neg(v):
    return tuple(-a for a in v)


def signed(w,i):
    return w[i-1] if i>0 else neg(w[-i-1])


def zero(w,r):
    return all(sum(z)==0 for z in zip(*(signed(w,i) for i in r)))


def rank(a):
    a = [[F(t) for t in r] for r in a]
    cnt = 0
    for i in range(len(a[0])):
        pivot = next((row for row in a if row[i]),None)
        if not pivot:
            continue
        cnt += 1
        a.remove(pivot)
        for row in a:
            t = row[i]/pivot[i]
            if t:
                for j,u in enumerate(pivot):
                    row[j] -= t*u
    return cnt


def alternatives(root, tmp, cases):
    from exact import branches, safe_rows
    words = compile_source(HERE/'words.cpp',tmp)
    sweep = compile_source(root/'order.cpp',tmp)
    tally = Counter()
    pending = []
    for k,t in enumerate(cases):
        frames = list(branches(t))
        if not frames:
            tally['linear'] += 1
        for x,w,d in frames:
            r = safe_rows(w,d)
            assert all(zero(w,q) for q in r)
            first = 5 if k==1249 else 1
            head = f'{len(w)} {len(r)}'
            text = '\n'.join(' '.join(map(str,row)) for row in r)+'\n'
            out = subprocess.check_output([words],input=(head+f' {first}\n'+text).encode())
            rows = out.splitlines()
            last = rows.pop()
            if last==b'repeat':
                assert any(max(Counter(row).values())>=3 for row in r)
                tally['repeat'] += 1
                continue
            assert last==f'total {len(rows)}'.encode()
            if not rows:
                tally['closed'] += 1
                continue
            tally['open'] += 1
            assert k==1249
            result = subprocess.check_output([sweep,'--orders'],input=(head+'\n'+text).encode())
            lines = result.splitlines(keepends=True)[:-1]
            assert hashlib.sha256(b''.join(lines)).hexdigest()==ORDERS
            assert sorted(rows)==sorted(s.rstrip() for s in lines)
            orders = [tuple(map(int,line.split()[1:])) for line in lines]
            pending.append((t,x,w,orders))
    assert tally==dict(linear=1091,repeat=136,closed=38,open=1)
    print('Prefix enumeration matched all 24,984 orders',dict(tally),flush=True)
    answer, = pending
    return answer


def frame(T,x,w,maps):
    # Equations from shared pairs plus the translation constraint.
    n = len(w)
    assert n==20 and len(x)==36 and len(x[0])==10 and not any(x[0])
    A = []
    for i,j in combinations(range(10),2):
        c = [k+10 for k,t in enumerate(T) if i in t and j in t]
        if len(c)==2:
            A.append([int(a in (i,j))-int(a in c) for a in range(36)])
    A.append([1]+[0]*35)
    assert rank(A)==26 and rank(x)==10
    assert all(cones.dot(eq,col)==0 for eq in A for col in zip(*x))
    assert all(any(t) for t in w)

    def delta(a,b):
        return tuple(u-v for u,v in zip(a,b))

    edges = [delta(x[p],x[j+10]) for j,t in enumerate(T) for p in t]
    assert set(w)|set(map(neg,w))==set(edges)|set(map(neg,edges))
    labels = tuple(range(1,n+1))+tuple(range(-1,-n-1,-1))
    # Exhaust all six *distinct* absolute labels and all relative signs.
    rows = []
    for ids in combinations(range(1,n+1),6):
        for signs in product((1,-1),repeat=5):
            t = tuple(u*v for u,v in zip(ids,(1,)+signs))
            if zero(w,t):
                rows.append(t)
    rows.sort()
    assert len(rows)==51

    def direction(v):
        if not any(v):
            return None
        k = next(t for t in v if t)
        return tuple(F(t,k) for t in v)

    forbidden = {direction(delta(x[a],x[b])) for g in [range(10),range(10,36)]
                 for a,b in combinations(g,2)}|set(map(direction,w))
    assert None not in forbidden
    strict = {(i,j) for i in labels for j in labels
              if direction(delta(signed(w,i),signed(w,j))) in forbidden}
    assert len(strict)==764

    def partners(r):
        if not r:
            return True
        return any((r[0],-i) not in strict and partners([j for j in r if j not in (r[0],i)])
                   for i in r[1:])

    while True:
        old = len(strict)
        safe = [r for r in rows if not partners(r)]
        for r in safe:
            for i in r:
                for j in r:
                    strict.update([(i,-j),(-i,j)])
        if len(strict)==old:
            break
    assert len(safe)==51 and len(strict)==1004
    for f in maps:
        m = {j:f[j-1] if j>0 else -f[-j-1] for j in labels}
        assert set(m.values())==set(labels)
        assert rank([list(v)+list(signed(w,i)) for v,i in zip(w,f)])==rank(w)==10
        assert {(m[i],m[j]) for i,j in strict}==strict
    for a,b,r in EXTRA:
        assert zero(w,(a,-b)+r+r)
        assert all((i,-j) in strict for i,j in combinations(r,2))
    print('Frame rank, 51 sextuples, 1004 strict differences and signed maps verified',flush=True)
    return rows,strict


def canon(i,j):
    return min((i,j),(j,i),(-i,-j),(-j,-i))


def build(rows,c):
    assert len(c)==257
    eq = Counter()
    for k,r in enumerate(rows):
        for j,s in enumerate(c[5*k:5*k+5],1):
            for i,scale in [(0,s),(j,-s)]:
                for t in r:
                    if t!=r[i]:
                        eq[canon(r[i],-t)] += scale
    for (a,b,r),p in zip(EXTRA,c[255:257]):
        for i,j in combinations(r,2):
            eq[canon(i,-j)] -= p
        eq[canon(a,-b)] += 2*p
    return eq


def arc(eq,seq,strict,sign,needed):
    # Arc sum of [i,j] by inclusion/exclusion on the two maximal proper subarcs.
    n = len(seq)
    s = seq+neg(seq)
    p,q = [0]*n,[0]*n
    for t in range(1,n):
        z = [p[i]+p[(i+1)%n]-q[(i+1)%n]+sign*eq[canon(s[i],s[i+t])] for i in range(n)]
        assert min(z)>=0
        if needed:
            needed = not any(a and (s[i-1],s[i]) in strict and (s[i+t],s[i+t+1]) in strict
                             for i,a in enumerate(z))
        q,p = p,z
    assert not needed


def orbit(s,maps):
    labels = set()
    for f in maps:
        values = [f[t-1] if t>0 else -f[-t-1] for t in s]
        values += list(neg(values))
        g = values.index(5)
        for d in [-1,1]:
            labels.add(tuple(values[(g+d*i)%40] for i in range(20)))
    return labels


def affine_check(root,w,rows,strict,o):
    data = json.loads((root/'affine.json').read_text())
    assert tuple(data['order'])==o
    full = o+neg(o)
    c = data['equalities']
    q = data['scale']
    assert len(c)==257 and q==30
    eq = build(rows,[-t for t in c[:-2]]+c[-2:])
    constant = 3*sum(c[-2:])
    for mult,labels,signs,weights,h in data['cuts']:
        assert mult>0 and min(weights)>=0 and sum(signs)==0 and set(signs)=={-1,1}
        assert zero(w,[r*s for r,s in zip(labels,signs)])
        a,b,t,*rest = labels
        left,right = sorted([full.index(a),full.index(b)])
        assert all((p,r) in strict for p in (a,b) for r in labels[2:])
        side = [s*(-1 if left<full.index(r)<right else 1) for r,s in zip(labels[2:],signs[2:])]
        assert side[1:]==[-side[0]]*3
        total = sum(weights)
        assert total>0 and prod(u**u for u in weights)**q * 2**h <= total**(q*total)
        for r,weight in zip(rest,weights):
            for p in [a,b]:
                eq[canon(p,r)] += mult*3*q*weight
                eq[canon(p,t)] -= mult*3*q*weight
        constant -= 3*mult*h
    assert constant==-2124123310778302508711129352
    arc(eq,o,strict,-1,False)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--source',type=Path,default=HERE.parent)
    args = ap.parse_args()
    root = args.source.resolve()
    sys.path.insert(0,str(root))
    from ptolemy import MAPS
    with tempfile.TemporaryDirectory(prefix='words10-') as tmp:
        cases = census(root,tmp)
        t,x,w,orders = alternatives(root,tmp,cases)
    rows,strict = frame(t,x,w,MAPS)
    seen = set()
    with gzip.open(root/'multipliers.txt.gz','rt') as f:
        for line in f:
            k,*c = map(int,line.split())
            assert 0<=k<len(orders) and sum(c[-2:])>=0
            arc(build(rows,c),orders[k],strict,1,sum(c[-2:])==0)
            seen.update(orbit(orders[k],MAPS))
    assert len(seen)==24980 and set(orders)==seen|orbit(orders[78],MAPS)
    print('Logarithmic certificates cover 24,980 orders',flush=True)
    affine_check(root,w,rows,strict,orders[78])
    cones.verify(root/'tree.txt',orders[78],lambda i:signed(w,i),strict)
    print('Exceptional order independently checked by affine cuts and 481 rational kernels')


if __name__=='__main__':
    main()
