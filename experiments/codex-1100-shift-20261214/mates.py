"""Disjoint runs with singleton atoms. Test the spacing and partner arguments."""
from itertools import combinations
from random import Random


def need(x):
    if not x:
        raise ArithmeticError("partner test failed")


def windows(weights,r):
    k = len(weights)
    s = max(0,k-2*r)
    sums = [0]
    for a in weights:
        sums += [x+a for x in sums]
    order = sorted(range(1,len(sums)), key=sums.__getitem__)
    need(all(sums[x]<sums[y] for x,y in zip(order,order[1:])))
    for i in range(len(order)-r+1):
        used = 0
        singles = set()
        mates = {}
        for x in order[i:i+r]:
            if used&x:
                break
            used |= x
            b = x & (-x)
            c = x-b
            if c==0:
                singles.add(b.bit_length()-1)
            elif c&(c-1)==0:
                j,h = b.bit_length()-1,c.bit_length()-1
                mates[j],mates[h] = h,j
        else:
            need(k-len(mates)<=4*len(singles)+3*s)
            need(k-bin(used).count("1")<=s+len(singles))
            yield i,sums[order[i]],sums[order[i+r-1]],used,singles,mates


def inspect(w,r,counters):
    s = max(0,len(w)-2*r)
    seq = list(windows(w,r))
    light = w[0]
    for shift in range(r):
        block = [e for e in seq if e[0]%r==shift and e[4]]
        need(len(block)<=65*(s+1))
        for j,X in enumerate(block):
            counters[0] += 1
            later = block[j+1:]
            need(sum(len(E[4]) for E in later)<=len(X[4])+s)
            need(sum(E[2]<X[1]+light for E in later)<=s+1)
            for E in later:
                need(all(X[3]&(1<<h)==0 for h in E[4]))
            marks = X[4]-{0}
            if not marks:
                continue
            need(w[max(marks)]-w[min(marks)]<light)
            # Even later windows without singletons must obey these implications.
            events = [(e,{e[5][a] for a in marks if a in e[5]})
                      for e in seq if e[0]>=X[0]+r and e[5]]
            for (Y,p),(Z,q) in combinations(events,2):
                if not p or Z[0]<Y[0]+r:
                    continue
                if Z[1]-Y[2]<light:
                    counters[3] += bool(p&q)
                    continue
                counters[1] += bool(q)
                need(not p&q)
                new = {Z[5][b] for b in p if b in Z[5]}
                counters[2] += len(new)
                need(all(a>max(marks) and not X[3]&(1<<a) for a in new))


def main():
    rng = Random(13579)
    c = [0]*4
    for k in range(4,11):
        for _ in range(42):
            w = sorted((rng.randrange(1,17)<<k)+(1<<i) for i in range(k))
            for r in range(2,k+1):
                inspect(w,r,c)
    print("singleton starts, disjoint records, new partners, short-gap conflicts",*c)
    need(min(c)>0)
    # Excluding the smallest atom matters. This first pair of singletons
    # spans more than the lightest weight.
    a = next(windows([1,4,8],2))
    need(a[4]=={0,1} and a[2]-a[1]>1)
    print("Rejected marking the globally smallest atom unconditionally")


if __name__=="__main__":
    main()
