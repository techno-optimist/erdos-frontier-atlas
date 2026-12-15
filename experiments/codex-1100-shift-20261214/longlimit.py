"""Small complete-order checks for longlimit.md. Standard library only."""
from collections import defaultdict
from itertools import combinations, product


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def dot(row, bits):
    return sum(x for i,x in enumerate(row) if bits >> i & 1)


def order(weights):
    require(min(weights)>0, "nonpositive atom")
    sums = [0]
    for w in weights:
        sums += [v+w for v in sums]
    seq = sorted(range(len(sums)),key=sums.__getitem__)
    require(all(sums[x]<sums[y] for x,y in zip(seq,seq[1:])), "ties")
    return seq,sums


def plan(h):
    """Cut gaps by decreasing scale. All current intervals align."""
    groups = [(0,len(h))]
    for i in sorted(range(len(h)),key=lambda j: -h[j]):
        yield groups,i
        new = []
        for lo,hi in groups:
            if lo<=i<hi:
                new.extend([(lo,i),(i+1,hi)])
            else:
                new.append((lo,hi))
        groups = new


def record(w,x,sums):
    k,r = len(w),len(x)
    q = 10*r*k
    h = tuple(1<<((sums[v]-sums[u]).bit_length()-1) for u,v in zip(x,x[1:]))
    rounded = [[4*k*n//g for n in w] for g in h]
    hashes = tuple(tuple(dot([a%q for a in row],u) for u in x) for row in rounded)
    require(len(set(zip(*hashes)))==r, "colliding targets")
    offsets = []
    for groups,i in plan(h):
        row = rounded[i]
        offset = tuple(dot(row,x[j])-dot(row,x[lo]) for lo,hi in groups
                       for j in range(lo,hi+1))
        require(max(map(abs,offset))<q, "large offset")
        offsets.append(offset)
    return h,hashes,tuple(offsets)


def collect(w,r):
    seq,sums = order(w)
    groups = defaultdict(list)
    for j in range(len(seq)-r+1):
        run = tuple(seq[j:j+r])
        if all(not (x&y) for x,y in combinations(run,2)):
            groups[record(w,run,sums)].append(run)
    return groups


def lift(w,r,t,signature,omit=None):
    k = len(w)
    q = 10*r*k
    h,hashes,offsets = signature
    n = t*k+r
    rows = []
    def marks(z):
        rows.append([0]*(k*t)+list(z))
    def copies(z,bias):
        for i in range(t):
            rows.append([0]*(k*i)+list(z)+[0]*(k*(t-i-1))+[-v for v in bias])
    marks([1]*r)
    if omit!="hash":
        for g,bias in zip(h,hashes):
            copies([4*k*a//g%q for a in w],bias)
    for s,((groups,i),bias) in enumerate(zip(plan(h),offsets)):
        if omit=="align":
            bias = [bias[j] if lo<=i<hi else 0 for lo,hi in groups
                    for j in range(lo,hi+1)]
        if s==0 or omit!="refine":
            copies([4*k*a//h[i] for a in w],bias)
        marks([int(j>i) for j in range(r)])
    copies(w,[0]*r)
    for j in range(n):
        rows.append([int(i==j) for i in range(n)])
    # Signed secondary entries allowed. Full row ranges fit this radix.
    radix = 1+max(sum(map(abs,row)) for row in rows)
    weights = [0]*n
    for row in rows:
        weights = [radix*a+b for a,b in zip(weights,row)]
    return weights


def replay(w,r,t,sig,accepted,omit=None):
    k = len(w)
    seq,_ = order(lift(w,r,t,sig,omit))
    index = [0]*len(seq)
    for j,x in enumerate(seq):
        index[x] = j
    starts = set()
    for selection in product(accepted,repeat=t):
        target = tuple((1<<(t*k+j)) + sum(x[j]<<(u*k) for u,x in enumerate(selection))
                       for j in range(r))
        pos = index[target[0]]
        if tuple(seq[pos:pos+r])!=target:
            return False
        require(all(not (x&y) for x,y in combinations(target,2)), "overlap")
        starts.add(pos)
    require(len(starts)==len(accepted)**t, "collapsed tuples")
    return True


def main():
    orders = families = runs = 0
    for k in range(1,5):
        for w in combinations(range(1,12),k):
            try:
                order(w)
            except ArithmeticError:
                continue
            orders += 1
            for r in range(2,k+2):
                for sig,accepted in collect(w,r).items():
                    require(replay(w,r,2,sig,accepted), "missed ordinary run")
                    families += 1
                    runs += len(accepted)**2
    print("Small orders, lifted families and predicted runs",orders,families,runs)
    # Two different runs with the same data.
    m = 2**20
    w = [m,m+256,m+1280,m+15361,m+15618,m+16644]
    groups = collect(w,3)
    sig = next(s for s,a in groups.items() if (1,2,4) in a)
    require((8,16,32) in groups[sig], "missing second run")
    require(replay(w,3,2,sig,groups[sig]), "missed product")
    print("Repeated signature, lifted runs",len(groups[sig])**2)
    # Six targets, both sides peel more than once.
    starts = [2**28]
    for gap in (1,16,2**20,2**12,2**8):
        starts.append(starts[-1]+gap)
    run = (1,2,4,8,16,32)
    for weights,x,t,omit in [
        (starts,run,2,None),
        ([100000,145006,245005,245262,253454],(3,8,16),2,"hash"),
        ([100036,100050,100051,108243],(2,4,8),3,"refine"),
        ([2**25+j for j in (0,260,65796,65925,68356)],(1,2,4,8),2,"align"),
        ([m+j for j in (0,16,8208,8209,8368)],(1,2,4,8),2,"align")]:
        groups = collect(weights,len(x))
        sig = next(s for s,v in groups.items() if x in v)
        require(replay(weights,len(x),t,sig,groups[sig]), "missed stress run")
        if omit:
            require(not replay(weights,len(x),t,sig,groups[sig],omit),
                    "bad lift survived")
    print("Passed six-channel lift. Rejected missing hashes, refinements and inactive-side offsets.")


if __name__=="__main__":
    main()
