"""Exact interval checks distinguishing the two threshold constants."""
from pathlib import Path
import sys
from math import factorial
# Normally the two supporting programs sit beside this one.
# An optional directory permits replay against a separate copy.
here=Path(sys.argv[1]).resolve() if len(sys.argv)==2 else Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from convex import lowword
from profile import F,S,UNIT,c,words,Ai0,beta,mul,scale,plus,tails

def ranges(l,r):
    # Return t*K1, t*K2.
    p=(-S//10**9,S//10**9)
    q=(-S//10**8,S//10**8)
    for gl,gh,h in words:
        low=S*gl**3*r.denominator**2//(UNIT**3*9*r.numerator**2)
        high=1+S*gh**3*l.denominator**2//(UNIT**3*9*l.numerator**2)
        if low>=32*S:
            continue
        f2=lowword(low,high)
        f5=c.pair(low,high,beta)[0]
        a=scale(plus(scale(f2,5),f5),1,2)
        p=plus(p,scale(a,h.numerator,h.denominator))
        b=mul((low,min(high,32*S)),f5)
        q=plus(q,scale(b,h.numerator,h.denominator))
    return mul(Ai0,p),mul(Ai0,q)

def first():
    def visit(l,r):
        p,_=ranges(l,r)
        if 97*S < 100*p[0] and 100*p[1]<112*S:return 1
        c.need(r-l>F(1,10**8))
        x=(l+r)/2
        return visit(l,x)+visit(x,r)
    cnt=visit(F('0.438'),F('1.5'))
    c.need(100*ranges(F('1.5'),F('1.5'))[0][1]<101*S)
    print('P band cells',cnt,flush=True)
    t=F(1,8000)
    n=400
    for j in range(n//8,n):
        l=F(j,n)
        a,_=ranges(l,l+F(1,n))
        t+=F(a[1],S)*(1-l)/l/n
    print('integral bound',float(t),flush=True)
    c.need(t<F(487,1000))

def second(n):
    t=F('0.705')
    d=t/n
    lo=[]; hi=[]
    c.need(n>1)
    for j in range(n):
        l=j*d
        r=l+d
        if r<=F(1,8):
            lo.append(0)
            hi.append(S//1000)
            continue
        _,b=ranges(max(l,F(1,8)),r)
        x=b[0]*r.denominator//r.numerator
        y=-(-b[1]*l.denominator//l.numerator)
        if l<F(1,8):
            x=0
            y=max(y,S//1000)
        c.need(max(x,0)<=y)
        lo.append(max(x,0))
        hi.append(y)
    total2=sum(x*y for x,y in zip(lo,reversed(lo)))
    total3=0
    for i,u in enumerate(hi):
        for j in range(n-i):
            k=n-1-i-j
            upper=hi[k] if k==0 else max(hi[k],hi[k-1])
            total3+=u*hi[j]*upper
    first=F(ranges(t,t)[1][1],S)/t
    twice=F(total2,S*S)*d
    thrice=F(total3,S**3)*d*d
    result=first-twice/5+2*thrice/75
    print('bins',n,'bounds for K2 and powers',*[float(x) for x in (first,twice,thrice,result)],flush=True)
    c.need(first<F(1236,1000) and twice>F(6206,1000) and thrice<F(28,1000))
    c.need(result<F(-4,1000))

if __name__=='__main__':
    tails()
    c.check_truncation()
    c.need(F(1385,1000)**3*64>9*18)
    c.need(80*18**3*1000<sum(F(45,2)**k/factorial(k) for k in range(60)))
    first()
    second(2400)
