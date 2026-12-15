"""Finite checks of the moving-carry construction for integer transitions."""
from itertools import product


def require(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def choices(r, m, t, descending=True):
    L = (m**t-1)//(m-1)
    for u in range((m-r)*L+1):
        for x in (reversed(range(r)) if descending else range(r)):
            yield x, tuple(((u+x*L)//m**j) % m for j in range(t))


def mask(r, m, x, digits):
    return (1 << x) + sum(1 << (r+m*j+y) for j, y in enumerate(digits))


def valid(seq):
    seen = 0
    for x in seq:
        if seen & x:
            return False
        seen |= x
    return True


def sorted_list(r, m, t):
    L = (m**t-1)//(m-1)
    k = r+m*t
    rows = [[int(i<r) for i in range(k)]]
    for j in range(t):
        rows.append([int(r+j*m<=i<r+(j+1)*m) for i in range(k)])
    rows.append([-i*L for i in range(r)] + [y*m**j for j in range(t) for y in range(m)])
    rows.append([-i for i in range(r)]+[0]*(m*t))
    base = max(sum(map(abs, row)) for row in rows)+1
    w = [0]*k
    for row in rows:
        w = [base*x+y for x,y in zip(w,row)]
    vals = [0]
    for i, x in enumerate(w):
        weight = (x << k)+(1 << i)
        require(weight>0, "nonpositive weight")
        vals += [v+weight for v in vals]
    order = sorted(range(len(vals)),key=vals.__getitem__)
    require(all(vals[a]<vals[b] for a,b in zip(order,order[1:])), "ties")
    return order


def main():
    lists = checked = carries = 0
    for r, t in product(range(2,8),range(1,6)):
        for m in range(r+1,r+5):
            small = (r+t*m<=15)
            if m**t>25000:
                continue
            seq = [mask(r,m,x,ds) for x,ds in choices(r,m,t)]
            windows = len(seq)-r+1
            require(windows == 1+r*(m-r)*((m**t-1)//(m-1)), "count")
            if small:
                order = sorted_list(r,m,t)
                start = order.index(seq[0])
                require(order[start:start+len(seq)]==seq,"wrong order")
                lists += 1
                checked += windows
            for j in range(windows):
                require(valid(seq[j:j+r]), "collision")
            carries += windows
    bad = [mask(3,4,x,ds) for x,ds in choices(3,4,2,False)]
    require(not valid(bad[1:4]), "increasing-order control")
    print("strict subset orders, checked starts, all carry tests", lists, checked, carries)
    print("rejected increasing tie order")


if __name__ == "__main__":
    main()
