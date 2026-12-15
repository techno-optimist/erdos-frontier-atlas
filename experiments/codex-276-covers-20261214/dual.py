"""Independent replay using lists of uncovered classes and residue signatures."""
from collections import Counter
from math import gcd, lcm, prod, isqrt
from functools import lru_cache

P=1821895895860356790898731230
BOUND=300
PRICE=6000
DEN=10**6
Q=(2,3,5,7,11,13,17,19)


def check(ok):
    if not ok: raise ArithmeticError("independent cover replay")


def ranks():
    # First vanishings of small primes by iterating Fibonacci values directly.
    out={}
    ps=[p for p in range(2,PRICE) if all(p%q for q in range(2,isqrt(p)+1))]
    x,y,old=1,1,1
    for i in range(1,BOUND+1):
        current=[p for p in ps if x%p==0]
        ps=[p for p in ps if x%p]
        v=x
        while gcd(v,old)>1:
            v//=gcd(v,old)
        for p in current:
            while v%p==0:
                v//=p
        while v>=PRICE:
            v//=PRICE
            current.append(PRICE)
        if current and all(i%j for j in range(21,i+1) if all(j%t for t in range(2,isqrt(j)+1))):
            out[i]=tuple(current)
        old*=x
        x,y=y,x+y
    check(min(ps)>=BOUND)
    return out


@lru_cache(maxsize=1000)
def reps(g,coords):
    # The full list of gcds to existing residues determines a tree orbit.
    first={}
    for a in reversed(range(g)):
        first[tuple(gcd(a-u,v) for v,u in coords)] = a
    return sorted(first.values())


def top(C,m,outside):
    return sum(sorted(list(C)+[outside]*m)[-m:]) if m else 0


def solve(n,exact):
    wins=[]
    nodes=0
    def recur(rows,U,L,start,paid):
        nonlocal nodes
        nodes+=1
        m=n-len(rows)
        if exact and paid>P:return
        if not U:
            wins.append((paid,rows))
            return
        if m==0:return
        bound=m*L//len(U)
        if exact:
            prices=sorted([price for pp in start.values() for price in pp]+[BOUND]*m)
            if paid*prod(prices[:m])>P:return
            limit=P//(paid*prod(prices[:m-1]))
            start={r:tuple(p for p in pp if p<=limit) for r,pp in start.items() if pp[0]<=limit}
        count={1:len(U)}
        caps=[]
        for r,pp in start.items():
            g=gcd(r,L)
            if g not in count:
                count[g]=max(Counter(a%g for a in U).values())
            c=(DEN*count[g]*g+r-1)//r
            caps.extend([(c,r)]*len(pp))
        outside=1+DEN*L//BOUND
        demand=len(U)*DEN
        if top((c for c,r in caps),m,outside)<demand:return
        for q in Q:
            if L%q:continue
            p=q
            while not L%(q*p):p*=q
            b=q-sum(r%p==0 for r,a in rows)
            if b<=0:continue
            if b>m:return
            forced=[c for c,r in caps if not r%p]
            free=[c for c,r in caps if r%p]
            if all(top(forced,j,outside)+top(free,m-j,outside)<demand for j in range(b,m+1)):return
        check(bound<=BOUND or (exact and paid*BOUND**m>P))
        omitted=[]
        for r,pp in sorted(start.items()):
            if r>bound:break
            price=pp[0]
            if any(r%d==0 and z<price for d,z in omitted):continue
            next_slots={}
            for s,other in start.items():
                if s<=r:continue
                valid=tuple(p for p in other if all(s%d or p<=z for d,z in omitted))
                if valid:next_slots[s]=valid
            if len(pp)>1:next_slots[r]=pp[1:]
            omitted.append((r,price))
            g=gcd(L,r)
            coords=tuple(sorted({(gcd(g,z),h%gcd(g,z)) for z,h in rows if gcd(g,z)>1}))
            M=lcm(L,r)
            check(M<=500000)
            lifts=[a+t for t in range(0,M,L) for a in U]
            for offset in reps(g,coords):
                rest=[a for a in lifts if a%r!=offset]
                if len(rest)<len(lifts):
                    recur(rows+((r,offset),),rest,M,next_slots,paid*price)
    recur((),[0],1,ranks(),1)
    print(n,nodes,len(wins),set(p for p,_ in wins))
    return nodes, wins


def main():
    for n,expected in enumerate([1641,10220,43598,10503,790],16):
        count, wins = solve(n,n>16)
        check(count==expected)
        check(len(wins)==(4 if n==17 else 0))
        for cost,path in wins:
            check(cost==P and len(path)==17 and lcm(*(r for r,a in path))==720)
            check(all(any(i%r==a for r,a in path) for i in range(720)))


if __name__=="__main__":
    main()
