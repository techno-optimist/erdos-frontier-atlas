"""Finite check of T_n through order 79 using dyadic Schur steps."""
from math import comb


def require(test, message):
    if not test:
        raise ArithmeticError(message)


def connected(limit):
    table = [None]
    for n in range(1,limit+1):
        p = [0]*comb(n,2)+[1]
        for k in range(1,n):
            i = comb(n-k,2)
            c = comb(n-1,k-1)
            for j, x in enumerate(table[k],i):
                p[j] -= c*x
        table.append(p)
        p = p.copy()
        for _ in range(1,n):
            y = 0
            for i, x in enumerate(p):
                y -= x
                p[i] = y
            require(p.pop()==0, 'division by q-1 failed')
        require(min(p)>=0 and (n == 1 or sum(p)==n**(n-2)), 'tree sum')
        yield n,p


def certify(p, bits):
    S = 1<<bits
    a = [x*S//p[0] for x in p]
    slopes = []
    for j in range(len(a)-1,0,-1):
        w = a.pop()
        if abs(w)>=S:
            return None
        slopes.append(w)
        if w:
            den = S*S-w*w
            # b = (a - (w/S)*reverse(a))/(1-w^2/S^2).
            # b[0]=S and the trailing zero was removed in the pop.
            m = a[1:]
            a = [S]+[(((x<<bits)-w*y)<<bits)//den for x,y in zip(m,reversed(m))]
    lower = S
    for j,w in enumerate(reversed(slopes),1):
        if w:
            lower -= ((abs(w)*lower + S-1)>>bits)+2*j
            if lower<=0:
                return None
    if lower<=len(p):
        return None
    return bits-lower.bit_length()+1


def main():
    highest = 0
    for n,p in connected(79):
        if n == 1:
            continue
        loss = certify(p,3*n+48)
        require(loss is not None,'failed at '+str(n))
        highest = n
        if n in (2,20,40,60,79):
            print('n =',n,'degree',len(p)-1,'bits charged',loss,flush=True)
    require(highest==79,'bad maximum')
    for p in ([1,1],[1,-3,1],[2,3],[3,7,4]):
        require(certify(p,256) is None,'undetected control')
    print('All 78 orders and four controls passed.',flush=True)


if __name__=='__main__':
    main()
