"""Finite examples for the growth regimes of g_r(k)."""
from itertools import combinations, product


def require(ok):
    if not ok:
        raise ArithmeticError("run test failed")


def valid(seq):
    union = 0
    for mask in seq:
        if union & mask:
            return False
        union |= mask
    return True


def sorted_masks(weights):
    sums = [0]
    for w in weights:
        sums += [w+x for x in sums]
    if len(set(sums))<len(sums):
        return None
    return sorted(range(len(sums)),key=sums.__getitem__)


def exact(k,r):
    require(2*k<3*r)
    if k<=r:
        return max(0,k-r+2)
    return k-r+3


def inspect(seq,k):
    counts = [0,0,0]
    for r in range(2,k+2):
        starts = []
        for i in range(1,len(seq)-r+1):
            run = seq[i:i+r]
            if not valid(run):
                continue
            starts.append(i)
            counts[0] += 1
            singles = [x.bit_length() for x in run if x&(x-1)==0]
            if singles:
                require(min(singles)>k-max(0,k-2*r)-2*len(singles))
            else:
                pairs = []
                for x in run:
                    y = [j+1 for j in range(k) if x >> j & 1]
                    if len(y)==2:
                        pairs.append(y)
                pairs.sort()
                require(all(u[1]>v[1] for u,v in zip(pairs,pairs[1:])))
                require(all(abs(i+j-k-1)<=3*(k-2*r) for i,j in pairs))
        if 2*k<3*r:
            require(len(starts)+int(valid(seq[:r]))<=exact(k,r))
        for i,j in combinations(starts,2):
            if j-i<r:
                require(j-i<=k-r+1)
                counts[1] += 1
            else:
                require(2*k>=3*r)
                counts[2] += 1
                if j-i==r:
                    require(k>=2*r-1)
    return counts


def diagonals(d,m,r):
    k = d*m
    indices = list(range(k))
    rows = [[int(i//m==j) for i in indices] for j in range(d)]
    rows += [[(i%m)*(int(i//m==j)-int(i<m)) for i in indices] for j in range(1,d)]
    rows.append([i if i<m else 0 for i in indices])
    rows += [[int(i==j) for i in indices] for j in indices]
    base = max(sum(map(abs,row)) for row in rows)+1
    w = [0]*k
    for row in rows:
        w = [base*x+y for x,y in zip(w,row)]
    require(min(w)>0)
    seq = sorted_masks(w)
    require(seq is not None)
    index = dict(zip(seq,range(len(seq))))
    def mask(z):
        return sum(1<<(j*m+v) for j,v in enumerate(z))
    count = cross = 0
    for x in product(range(m-r+1),repeat=d):
        p = index[mask(x)]
        require(seq[p:p+r]==[mask([v+j for v in x]) for j in range(r)])
        count += 1
    if d==2:
        for j in range(m-r):
            for x in range(m-j):
                p = index[mask([x,x+j])]
                require(valid(seq[p:p+r]) and p+r<=len(seq))
                cross += int(x+r>m-j)
        if (m,r)==(4,3):
            # Using the next row too admits a repeated second coordinate.
            p = index[mask([2,3])]
            require(seq[p:p+r]==[mask(z) for z in ([2,3],[0,2],[1,3])])
            require(not valid(seq[p:p+r]))
    return count,cross


def main():
    cases = [0]*3
    lists = 0
    for k in range(1,6):
        for w in combinations(range(1,17),k):
            seq = sorted_masks(w)
            if seq is not None:
                lists += 1
                cases = [a+b for a,b in zip(cases,inspect(seq,k))]
    print("Lists, positive windows, overlapping pairs, separated pairs",lists,*cases)
    for k in range(1,13):
        seq = sorted_masks([(1<<k)+(1<<i) for i in range(k)])
        for r in range(max(2,2*k//3+1),k+3):
            require(sum(valid(seq[i:i+r]) for i in range(len(seq)-r+1))==exact(k,r))
    total = crossed = 0
    for d in range(1,5):
        for m in range(2,min(9,16//d+1)):
            for r in range(2,m+1):
                a,b = diagonals(d,m,r)
                total += a
                crossed += b
    print("Diagonal starts, additional boundary-crossing starts",total,crossed)
    print("Passed exact examples and rejected crossing from a row of length r")


if __name__=="__main__":
    main()
