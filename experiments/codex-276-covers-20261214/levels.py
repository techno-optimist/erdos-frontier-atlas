"""Check local lines, ranks, collisions and exponent arithmetic in the sieve notes."""
from fractions import Fraction as F
from math import gcd


def need(t):
    if not t:
        raise ArithmeticError("level calculation")


def slopes(p):
    # Elements of F_p[phi] in the basis (1,phi), phi^2=phi+1.
    # Do not assume a field. Conjugation and norms work at split primes too.
    def mul(x,y):
        a,b=x
        c,d=y
        return ((a*c+b*d)%p,(a*d+b*c+b*d)%p)

    def bar(x):
        a,b=x
        return ((a+b)%p,-b%p)

    def divide(x,y):
        v=bar(y)
        n,z=mul(y,v)
        need(z==0 and n!=0)
        return mul(mul(x,v),(pow(n,-1,p),0))

    phi=(0,1)
    one=(1,0)
    alpha=divide(bar(phi),phi)
    fib=[0,1]
    while fib[-1]:
        fib.append((fib[-1]+fib[-2])%p)
    r=len(fib)-1
    need((p-1)%r==0 or (p+1)%r==0)
    while len(fib)<2*r+3:
        fib.append((fib[-1]+fib[-2])%p)
    luc=[(2*fib[j+1]-fib[j])%p for j in range(2*r+2)]
    # Each endpoint ratio is a unique projective direction.
    ratios={}
    for w in [(i,1) for i in range(p)]+[one]:
        if mul(w,bar(w))==(0,0):
            continue
        x=divide(w,bar(w))
        need(x not in ratios)
        ratios[x]=w
    n=len(ratios)
    need(n==p+1 or n==p-1)
    values=[]
    y=one
    for j in range(2*r):
        if j:
            need((y==one)==(j%r==0))
        a,b=fib[j:j+2]
        c,d=luc[j:j+2]
        need((a*d-b*c)%p in (2,p-2))
        x,z=ratios[y],ratios[mul((-1,0),y)]
        need((a*x[0]+b*x[1])%p==0 and (c*z[0]+d*z[1])%p==0)
        need(x!=z)
        values.append(y)
        y=mul(y,alpha)
    for j in range(r):
        for t in range(r):
            need(mul(values[j],values[t])==values[j+t])
    return r,n


def levels():
    s=F('4.27')
    a=F('.162')
    need(2*a*s < (4+a)/3-F('.001'))
    need(F(3,8)*F('4.2666')<F('1.59999'))
    need(2*F('.2128')*s<F(20,11))
    tau=F('.00001')
    for a,theta,cap,window in [
            (F('.216'),F('1.845'),F('.581'),F(8,5)),
            (F('.2209'),F('1.8866'),F('.6996'),F(5,3))]:
        mu=6-10*(1-tau)/theta
        need(2*a*s<theta and mu<cap and 3*theta-4+4*tau<window)
        need(21*a<5)
        if cap<F(3,5):
            need(cap-F(1,12)<F('.499')-F('.0002'))
            need((cap+F(1,12))/2<F(2,3)*F('.499')-F('.0002'))
        else:
            need(cap+F(3,10)<1 and 2*cap<F(7,5))
        print("index exponent",a,"height exponent",a/2,"direction exponent",mu)
    # Raising a while keeping the two current bounds would lose the margin.
    need(2*F('.221')*s>F(100,53))


if __name__=='__main__':
    levels()
    data=[slopes(p) for p in range(3,180,2) if p!=5 and all(p%d for d in range(2,p))]
    need(any(n%5==0 for r,n in data))
    need(any(2520%r for r,n in data))
    print("Checked",len(data),"primes,",sum(r*r for r,n in data),"ratio products")
