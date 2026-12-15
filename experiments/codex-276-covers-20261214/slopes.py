"""Independent #276 minimum-start replay via CRT and one-sided continued fractions."""
from math import gcd, lcm, prod
from itertools import product
from pathlib import Path
from functools import lru_cache

BOUND = 106276436867


def need(ok):
    if not ok:
        raise ArithmeticError("slope check failed")


@lru_cache(None)
def ranked_primes(r):
    f = [0,1]
    for i in range(2,r+1):
        f.append(f[-1]+f[-2])
    n = f[r]
    for d in range(1,r):
        t = gcd(n,f[d])
        while t>1:
            n //= t
            t = gcd(n,f[d])
    ps=[]
    k=2
    while k*k<=n:
        if n%k==0:
            ps.append(k)
            while n%k==0:
                n//=k
        k+=1
        need(k<1000000)
    if n>1:
        ps.append(n)
    return ps


def candidates(path):
    sets = set()
    for line in Path(path).read_text().splitlines():
        data = tuple(map(int,line.split()))
        need(len(data)==34)
        rs, residues = data[::2], data[1::2]
        period = lcm(*rs)
        groups = [[] for _ in rs]
        # Each private residue is compulsory in its shrunken class.
        for t in range(period):
            indices = [i for i in range(len(rs)) if t%rs[i]==residues[i]]
            need(indices)
            if len(indices)==1:
                groups[indices[0]].append(t)
        options = []
        for r, group in zip(rs,groups):
            need(group)
            common = gcd(period,*(t-group[0] for t in group))
            options.append([(b,p) for b in range(r,common+1,r)
                            if not common%b for p in ranked_primes(b)])
        for system in product(*options):
            if len({p for _,p in system})==len(rs):
                sets.add(tuple(sorted(system)))
    return sorted(sets,key=lambda s:prod(p for _,p in s))


def constraints(p,P):
    # The row for x_t is (F_{t-1},F_t). An absent slope forces p|x_0.
    a,b = 1,0
    row = [None]
    e = P//p * pow(P//p,-1,p)
    while True:
        a,b = b,(a+b)%p
        if not b:
            break
        row.append((-a * pow(b,-1,p) % p)*e)
    return row


def classes(rs):
    period = lcm(*rs)
    full = (1<<period)-1
    masks = [[full//((1<<r)-1)<<t for t in range(r)] for r in rs]
    pop = int.bit_count if hasattr(int,"bit_count") else lambda v:bin(v).count("1")

    def rec(seen, old_period, indices):
        if seen == full:
            need(len(indices)==len(rs))
            yield indices
            return
        i = len(indices)
        missing = full ^ seen
        total = pop(missing)
        if sum(max(pop(a & missing) for a in row) for row in masks[i:]) < total:
            return
        for h in range(gcd(old_period,rs[i])):
            m = seen | masks[i][h]
            if m != seen:
                yield from rec(m,lcm(old_period,rs[i]),indices+(h,))
    yield from rec(0,1,())


def small_pair(X,S,P):
    # x_0=Xu, x_1=v, v ≡ C u mod Z. If primitive and positive,
    # v=C u−Z h implies h/u reduced and |C/Z−h/u|<1/(2u²)
    # since 2uv <= 2 BOUND² / X < Z. Enumerate convergents only.
    Z = P//X
    C = X*S % Z
    a,b = Z,C
    u0,u1 = 0,1
    sign = 1
    while b>BOUND:
        q,r = divmod(a,b)
        a,b = b,r
        u0,u1 = u1,u0+q*u1
        sign = -sign
    x = X*u1
    if x<=BOUND and b and sign>0 and gcd(x,b)==1:
        return x,b
    return None

def solve(system):
    rs,ps=zip(*system)
    P = prod(ps)
    need(2*BOUND**2 < P)
    rows = [constraints(p,P) for p in ps]
    need(tuple(map(len,rows))==rs)
    period = lcm(*rs)
    count = 0
    starts = []
    # Cache all assignment orbits for each rank tuple.
    for path in paths(rs):
        count += 1
        for i in range(period):
            X,S = 1,0
            for p,row,r,t in zip(ps,rows,rs,path):
                v = row[(t+i)%r]
                if v is None:
                    X *= p
                else:
                    S += v
            pair=small_pair(X,S,P)
            if pair:
                starts.append(pair)
    need(len(set(starts))==len(starts))
    for a,b in starts:
        for _ in range(period):
            need(gcd(a,P)>1)
            a,b = b,(a+b)%P
    print(P,period,count,count*period,sorted(starts),flush=True)
    return count*period,starts


@lru_cache(1)
def paths(rs):
    return tuple(classes(rs))


def main():
    import sys
    sets = candidates(sys.argv[1])
    print("potential prime sets",len(sets),flush=True)
    counts = 0
    hits = []
    for system in sets:
        count,pairs = solve(system)
        counts += count
        hits.extend(pairs)
    need(len(sets)==22 and counts==13271040)
    need(sorted(hits)==[(BOUND,35256392432),(BOUND,71020044435)])
    print("assignments",counts,"primitive positive pairs",sorted(hits))


if __name__ == "__main__":
    main()
