"""Rational verification of the initial brackets for d=2,3,4,5."""
from fractions import Fraction as F
import json


def check(ok,why):
    if not ok:
        raise ArithmeticError(why)


def row(d,l,u,minimum):
    L=max(minimum,l*(1+l)**d)
    p=l/(1+l)
    q=u/(1+u)
    w=F(0)
    m=0
    while w<u:
        w=L*(1+w)/(L+1+w)
        m+=1
        check(m<=8,"bracket width")
    delta=F(1) if l<=2 else 1/(l-1)
    D=F((m+1)*(2*m+1),6)/L
    x=F(m,m+1)/p
    bound=(1-D*(1+d*q)*x)/2-(1-p)*delta/(d-1)
    check(bound>F(1,100),"projection")
    return bound


def main():
    # Lower endpoints for r and lambda at p=1/sqrt(d).
    cases=[(2,241,28),(3,136,18),(4,100,16),(5,80,15)]
    output={}
    for d,start,L in cases:
        # Use p <= 1/sqrt(d) by rational squaring.
        q={2:707106,3:577350,4:500000,5:447213}[d]
        p=F(q,10**6)
        check(d*p*p<=1 and p/(1-p)>=F(start,100),"profile start")
        check(p/(1-p)**(d+1)>=L,"activity start")
        upper=p+F(1,10**6)
        check(d*upper*upper>1,"endpoint upper")
        r0,r1=p/(1-p),upper/(1-upper)
        L0,L1=p/(1-p)**(d+1),upper/(1-upper)**(d+1)
        lo=hi=F(0)
        for _ in range({2:3,3:2,4:2,5:1}[d]):
            check(hi<r0,"endpoint lower path")
            lo=L0*(1+lo)/(L0+1+lo)
            hi=L1*(1+hi)/(L1+1+hi)
        check(lo>r1,"endpoint upper path")
        bounds=[row(d,F(j,100),F(min(400,j+10),100),L)
                for j in range(start,400,10)]
        output[d]=[len(bounds),int(1000*min(bounds))]
    print(json.dumps({"intervals_and_margin_thousandths":output}))


if __name__=="__main__":
    main()
