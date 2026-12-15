"""Complete rank and starting-pair checks for all 17-prime covers."""
from collections import Counter
from itertools import combinations, product
from math import gcd, lcm, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from primefree import need, tables, search, START, TARGET, LIMIT
from primepairs import coordinates, shortest

CUTOFF = 270
A = max(START)


def expand(path):
    # A rank before replacements divides the gcd of private differences.
    period = lcm(*(r for r,h in path))
    ranks = set()
    for j,(r,h) in enumerate(path):
        private = [k for k in range(h,period,r)
                   if all((k-a)%b for i,(b,a) in enumerate(path) if i!=j)]
        need(private)
        d = gcd(period, *(k-private[0] for k in private))
        ranks.update(b for b in range(r,d+1,r) if d%b==0)
    return ranks


def factors(ranks):
    # Trial-factor each relevant primitive part exactly.
    vals = {}
    f = [0,1]
    for r in range(2,max(ranks)+1):
        f.append(f[-1]+f[-2])
        if r not in ranks:
            continue
        v = f[-1]
        for x in f[1:-1]:
            while gcd(x,v)>1:
                v //= gcd(x,v)
        a,d = [],2
        while v>1:
            if d*d>v:
                d = v
            if v%d==0:
                a.append(d)
            while v%d==0:
                v //= d
            d += 1
        vals[r] = a
    return vals


def signature(path):
    return tuple(tuple(gcd(r,s,h-t) for s,t in path) for r,h in path)


def classify():
    reduced = search(tables(CUTOFF),17,cutoff=CUTOFF)
    ranks = sorted(set().union(*(expand(path) for c,path in reduced)))
    need(len(reduced)==42 and len(ranks)==23 and max(ranks)==216)
    vals = factors(ranks)
    table = [(r,LIMIT) for r in ranks for _ in vals[r]]
    need(len(table)==26)
    full = search(table,17,cutoff=CUTOFF)
    jobs,seen,orbits = [],set(),Counter()
    for _,path in full:
        counts = Counter(r for r,h in path)
        period = lcm(*counts)
        need(2160%period==0 and all(any(i%r==h for r,h in path) for i in range(period)))
        size = prod(len(coordinates(path,q)) for q in (2,3,5))
        sig = signature(path)
        for choice in product(*(combinations(vals[r],k) for r,k in counts.items())):
            pr = sum(choice,())
            need((pr,sig) not in seen and len(set(pr))==17)
            seen.add((pr,sig))
            jobs.append((path,pr))
            orbits[pr] += size
    common = set.intersection(*(set(pr) for pr in orbits))
    print("primes by rank", vals)
    print("rank lists", len({tuple(r for r,h in path) for _,path in full}))
    print("representatives",len(full),"labelled",len(jobs),"prime sets",len(orbits))
    print("common primes", sorted(common), "minimum largest prime", min(map(max,orbits)))
    print("residue systems",sum(orbits.values()))
    for pr,size in sorted(orbits.items(),key=lambda t:prod(t[0])):
        print(size, sorted(set(pr)-common))
    need(len(full)==64 and len(orbits)==22 and sum(orbits.values())==13271040)
    return jobs


def project(path,pr):
    # Select a subtuple with product > 2 A^2. The score only affects speed.
    nodes = {}
    for j,(r,h) in enumerate(path):
        for q in (2,3,5):
            v = 1
            while r%(v*q)==0:
                d = nodes.setdefault((q,v,h%v),{})
                v *= q
                d[h%v] = d.get(h%v,0) | (1<<j)
    levels = [(q,tuple(d.values())) for (q,v,h),d in nodes.items()]
    best = None
    order = sorted(range(17), key=pr.__getitem__)

    def choose(m,omit,n):
        nonlocal best
        if n:
            j = order[n-1]
            choose(m,omit,n-1)
            if m//pr[j] > 20*A*A:
                choose(m//pr[j],omit|(1<<j),n-1)
            return
        score = 1
        for q,children in levels:
            for bits in children:
                if bits & ~omit:
                    score *= q
                    q -= 1
        t = (score,-m,omit)
        if best is None or t<best:
            best = t

    choose(prod(pr),0,17)
    return tuple((r,h,p) for i,((r,h),p) in enumerate(zip(path,pr))
                 if not (best[2]>>i)&1)


def candidates(path,pr):
    T = prod(pr)
    need(T>2*A*A and all(2160%r==0 for r,h in path))
    info = []
    for (r,h),p in zip(path,pr):
        f = [0,1]
        for _ in range(r):
            f.append(f[-2]+f[-1])
        z = T//p
        info.append([(p,0)]+[(1,z*((-f[h-1]*pow(z*f[h],-1,p))%p))
                             for h in range(1,r)])
    coords = [coordinates(path,q) for q in (2,3,5)]
    out = set()
    for x,y,z in product(*coords):
        g,c = 1,0
        for a,b,d,values in zip(x,y,z,info):
            i,j = values[(a+b+d)%len(values)]
            g *= i
            c += j
        t = T//g
        a,b = shortest(g,g*c%t,t)
        if 0<a<=A and 0<b<=A and gcd(a,b)==1:
            out.add((a,b))
    return prod(map(len,coords)),out


def covers(pair,T):
    a,b = pair
    for i in range(2160):
        if gcd(a,T)==1:
            return False
        a,b = b,(a+b)%T
    return True


def main():
    jobs = classify()
    keys,tests,small = set(),0,set()
    for path,pr in jobs:
        sub = project(path,pr)
        labels = tuple(p for r,h,p in sub)
        reduced = tuple((r,h) for r,h,p in sub)
        key = labels,signature(reduced)
        if key in keys:
            continue
        keys.add(key)
        size,found = candidates(reduced,labels)
        tests += size
        small.update(found)
    print("projections", len(keys), "lattices", tests, "small pairs", len(small))
    products = {prod(pr) for path,pr in jobs}
    hits = {(pair,t) for pair in small for t in products if covers(pair,t)}
    print("successes",sorted(hits))
    need(hits=={(START,TARGET),((A,A-START[1]),TARGET)})


if __name__=="__main__":
    main()
