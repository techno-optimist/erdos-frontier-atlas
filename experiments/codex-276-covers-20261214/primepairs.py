"""Find the smallest starting pairs for the minimum product."""
from itertools import product
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from primefree import need, tables, search, TARGET, START, COVER, witness


def coordinates(path, q):
    # Residues modulo the q-part of each rank, preserving the depth of
    # agreement for every two such residues.
    out = [()]
    mod = []
    for i,(r,h) in enumerate(path):
        v = 1
        while r%(q*v)==0:
            v *= q
        mod.append(v)
        tests = [(j,min(v,mod[j]),gcd(h-path[j][1],min(v,mod[j])))
                 for j in range(i)]
        out = [past+(a,) for past in out for a in range(v)
               if all(gcd(a-past[j],w)==z for j,w,z in tests)]
    crt = [(r//v)*pow(r//v,-1,v) for (r,h),v in zip(path,mod)]
    return [tuple((a*b)%r for a,b,(r,h) in zip(row,crt,path)) for row in out]


def shortest(g,h,t):
    # Lattice (g,h), (0,t).
    a,b,c,d = g,h,0,t
    while True:
        u,v = a*a+b*b,c*c+d*d
        if u>v:
            a,b,c,d,u = c,d,a,b,v
        dot = a*c+b*d
        if 2*abs(dot)<=u:
            return (a,b) if a>=0 else (-a,-b)
        m = (2*dot+u)//(2*u)
        c,d = c-m*a,d-m*b


def check(groups):
    T = max(START)
    need(2*T*T < TARGET)
    price = sorted((r,p) for r,p in tables() if p in COVER)
    info = []
    for r,p in price:
        f = [0,1]
        for _ in range(r):
            f.append(f[-2]+f[-1])
        z = TARGET//p
        info.append([(p,0)]+[(1,z*((-f[h-1]*pow(z*f[h],-1,p))%p))
                             for h in range(1,r)])
    results = []
    for cost,path in groups:
        need(cost==TARGET and [r for r,h in path]==[r for r,p in price])
        coords = [coordinates(path,q) for q in (2,3,5)]
        need([len(c) for c in coords] == [32,36,120])
        for x,y,z in product(*coords):
            g,c = 1,0
            for a,b,d,values in zip(x,y,z,info):
                i,j = values[(a+b+d)%len(values)]
                g *= i
                c += j
            t = TARGET//g
            a,b = shortest(g,g*c%t,t)
            if 0<a<=T and 0<b<=T and gcd(a,b)==1:
                results.append((a,b))
    return sorted(set(results))


if __name__=="__main__":
    table = tables()
    paths = search(table,17,TARGET)
    need(len(paths)==4)
    pairs = check(paths)
    need(pairs == [START, (START[0],START[0]-START[1])])
    for pair in pairs:
        witness(table,pair)
    print("minimum starts at the minimum product", pairs)
