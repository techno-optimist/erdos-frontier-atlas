"""Exact checks for a path length above 2.00005. Python 3.9+."""
from fractions import Fraction as F
from math import comb

def check(cond):
    if not cond:
        raise ArithmeticError("failed bound")

def c(x, y=0):
    return F(x), F(y)

def add(a,b):
    return a[0]+b[0], a[1]+b[1]

def mul(a,b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]

def scale(a,k):
    return (a[0]*k,a[1]*k)

def low(a):
    return max(abs(a[0]),abs(a[1]))

def high(a):
    return abs(a[0])+abs(a[1])

def horner(P,a,d):
    # Expansion of P(a+td) in powers of t.
    out=[P[-1]]
    for coefficient in reversed(P[:-1]):
        out=[add(z,w) for z,w in zip([coefficient]+[mul(d,t) for t in out],
                                    [mul(a,t) for t in out]+[c(0)])]
    return out

def certify(polys,amount,depth=12):
    # At every t in [0,amount], some polynomial in the list is positive.
    # Convert each to the Bernstein basis on this interval and clear denominators.
    from math import lcm
    def row(P):
        n=len(P)-1
        p=[v*amount**j/comb(n,j) for j,v in enumerate(P)]
        r=[sum(comb(k,j)*p[j] for j in range(k+1)) for k in range(n+1)]
        d=lcm(*(v.denominator for v in r))
        return [int(v*d) for v in r]
    def half(r):
        n=len(r)-1
        a,b=[],[]
        while r:
            a.append(r[0]<<n)
            b.append(r[-1]<<n)
            r=[x+y for x,y in zip(r,r[1:])]
            n-=1
        return a,b[::-1]
    def visit(rows,i):
        if any(min(r)>0 for r in rows):return 1
        check(i>0)
        return sum(visit(part,i-1) for part in zip(*(half(r) for r in rows)))
    return visit([row(P) for P in polys],depth)

s=F(3,1000)
rho=1-F(1,10**25)
X=(13019240,-11562774,-20469680)
H=(-65233648,217090269,-198897689)
Q=[c(0)]+[scale(c(x,-h),F(1,10**8)) for x,h in zip(X,H)]
Q += [scale(c(-H[k-1],X[k-1]),s**(7-2*k)/10**8) for k in (3,2,1)]
Q += [c(0,-1)]

centers=[
    (-110491617,-767457),(-17220666,102314144),(-14591099,-98339154),
    (70351689,15915213),(50255001,-16195551),(21696692,-2927196)]
A=[scale(c(x,y),F(1,10**8)) for x,y in centers]
r=F(1,10**6)
check(rho**7*(1+F(1,10**24))>1)
check(F(1,10**24)<s**7*F(9,10**6))
for i,a in enumerate(A):
    check(all(low(add(a,scale(b,-1)))>2*r for b in A[:i]))
    z=horner(Q,a,c(1))
    check(high(z[1])+sum(j*high(z[j])*r**(j-1) for j in range(3,8))
          <2*low(z[2])*r)
    error=sum(high(z[j])*r**j for j in range(1,8))
    x,y=z[0]
    if i<5:
        check(x+error<-F(9,10**6))
    else:
        check(F('.020610')<x-error and x+error<F('.020612'))
        check(F('.05888')<y-error and y+error<F('.05889'))
print("Six critical discs and their levels pass")

# Boundary of the rectangle enclosing the two slit branches.
left,right=F('.105'),F('.36')
bottom,top=F('-.2'),F('.06')
corners=[c(left,bottom),c(left,top),c(right,top),c(right,bottom)]
edges=[]
for a,b in zip(corners,corners[1:]+corners[:1]):
    x,y=zip(*horner(Q,a,add(b,scale(a,-1))))
    def outside(t,lo,hi):
        return [[lo-t[0]]+[-v for v in t[1:]],[t[0]-hi]+list(t[1:])]
    edges.append(certify(outside(x,F('-.00001'),F('.02062'))+
                         outside(y,F('.05887'),F('.0589')),F(1)))
print("Slit boundary passes, subinterval counts",edges)

# The rays end near seventh roots of unity.
dirs=[c('.433884','.900969'),c('-.781831','-.623490')]
a=c('.217','-.029')
rays=[]
for d in dirs:
    eta=mul(c(0,1),d)
    v=horner([c(-1)]+[c(0)]*6+[c(1)],eta,c(1))
    rad=F(1,10**5)
    check(high(v[0])+sum(high(v[j])*rad**j for j in range(2,8))
          <low(v[1])*rad)
    edge=horner(Q,a,d)
    T=[2*z[0] for z in edge]+[F(0)]*7
    for i,(x,y) in enumerate(edge):
        for j,(u,v) in enumerate(edge):
            T[i+j]-=s**7*(x*u+y*v)
    rays.append(certify([T],1/s))
print("Positive rays and root locations pass, subinterval counts",rays)

# Rouché around every seventh root and close the projection estimate.
rad=F(1,10**8)
err=2*sum(high(Q[k])*s**(7-k) for k in (1,2,3))*F('1.01')**6
check(err<F(1,10**9))
for t in (rad,2*rad):
    check(err+sum(comb(7,j)*t**j for j in range(2,8))<7*t)
check((1+F('.01'))**7-1+err<1)
D=add(*dirs)
check(left>0 and D[0]<0 and D[1]>0)
gain=-D[0]*left-D[1]*top-F('.00002')
check(rho*(2+s*gain)>F('2.00005'))
print("Path length exceeds 2.00005")
