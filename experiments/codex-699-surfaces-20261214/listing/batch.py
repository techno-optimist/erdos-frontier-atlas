"""Small exact block search, low coefficients first. See batch.md.
For transparency use schoolbook products and direct evaluation instead of fast arithmetic.
"""
from math import comb, gcd, isqrt, prod
from random import Random


def check(t):
    if not t:
        raise ArithmeticError("bad block result")


def value(f,x):
    y = 0
    for a in reversed(f):
        y = y*x+a
    return y


def shift(f,t):
    return [sum(f[i]*comb(i,j)*t**(i-j) for i in range(j,len(f))) for j in range(len(f))]


def product(fs,N):
    if len(fs)==1:
        return fs[0]
    k = len(fs)//2
    f,g = product(fs[:k],N),product(fs[k:],N)
    h = [0]*(len(f)+len(g)-1)
    for i,x in enumerate(f):
        for j,y in enumerate(g):
            h[i+j] = (h[i+j]+x*y)%N
    return h


def shares(f,a,b,N):
    check(a<=b and N>=2)
    w = isqrt(b-a+1)
    q = (b-a+1)//w
    poly = product([shift(f,j) for j in range(w)],N)
    xs = [a+i*w for i in range(q)]
    vals = [value(poly,x)%N for x in xs]
    check(vals == [prod(value(f,x+j) for j in range(w))%N for x in xs])
    return (any(gcd(y,N)>1 for y in vals) or
            any(gcd(value(f,x),N)>1 for x in range(a+w*q,b+1)))


def split(N,K):
    small = [1]
    while N>1 and K>=2 and shares([0,1],2,K,N):
        a,b = 2,K
        while a<b:
            m = (a+b)//2
            if shares([0,1],a,m,N):
                b = m
            else:
                a = m+1
        base = list(small)
        d = 1
        while N%a == 0:
            N //= a
            d *= a
            small.extend([d*t for t in base])
    return small,N


def roots(f,y):
    if len(f)==2:
        a,b = y-f[0],f[1]
        if a%b==0:
            yield a//b
    else:
        c,b,a = f
        D = b*b-4*a*(c-y)
        if D>=0 and isqrt(D)**2==D:
            for z in (-b+isqrt(D),-b-isqrt(D)):
                if z%(2*a)==0:
                    yield z//(2*a)


def divisors(f,a,b,N):
    check(N>0 and a<=b and len(f) in (2,3) and f[-1]!=0 and gcd(*f)==1)
    small,R = split(N,b-a+1)
    out = {x for d in small for y in (-d,d) for x in roots(f,y) if a<=x<=b}
    def visit(l,r):
        if not shares(f,l,r,R):
            return
        if l==r:
            z = value(f,l)
            if z and N%z==0:
                out.add(l)
        else:
            m = (l+r)//2
            visit(l,m)
            visit(m+1,r)
    if R>1:
        visit(a,b)
    return out


if __name__=="__main__":
    rng = Random(1729)
    tests = [
        ([0,1], -32,32, 2**7*3**2*7),
        ([89,1], -40,40, 2**4*7*89*103),
        ([0,0,1], -8,8, 17**2*19),
        ([1,2,1], -20,20, 2**4*3**4),
        ([2,-3,1], 1,1, 1),
        ([-1,0,1], -8,7, 1),
        ([0,1], 17,33,17*29),
        ([101,0,1], -40,40, 101*103),
    ]
    while len(tests)<256:
        f = [rng.randint(-20,20) for _ in range(rng.randrange(2,4))]
        a,b = -rng.randint(1,49),rng.randint(0,50)
        x = rng.randint(a,b)
        z = value(f,x)
        if z and f[-1] and gcd(*f)==1:
            tests.append((f,a,b,abs(z)*rng.choice((1,2,3,23,79,401,617*701))))
    count = 0
    for f,a,b,N in tests:
        hit = divisors(f,a,b,N)
        truth = {x for x in range(a,b+1) if value(f,x) and N%value(f,x)==0}
        check(hit==truth)
        count += len(hit)
    # 0 is a multiple root modulo a rough prime.
    check(0 in divisors([101,0,1],-40,40,101))
    # Smooth values can be the only successes, even when R>1.
    check(divisors([0,1],-3,3,8*101)=={-2,-1,1,2})
    print("Exact batch tests",len(tests),"hits",count,"rough and smooth controls passed")
