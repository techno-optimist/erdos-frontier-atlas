"""Independent quadrature check of the two shifted signs, including controls."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
from runpy import run_path
import json

HERE=Path(__file__).resolve().parent
M=run_path(str(HERE/"curvature.py"))
I,S,need,join=(M[x] for x in ("I","S","need","join"))
H=128


def anchor(d):
    def data(lam):
        def path(k):
            a=join(lam)
            for _ in range(k-1):
                a=join(lam,a)
            return a
        if d==2:
            # The root's child splits into two explicit subtrees.
            a=join(lam,join(lam,path(1),path(1)),join(lam,path(1),path(2)))
            b=join(lam,a)
            c=join(lam,join(lam,path(1),path(2)),b)
            return join(lam,c)
        a=join(lam,path(2),path(6))
        b=join(lam,path(1),a)
        for _ in range(4):
            b=join(lam,b)
        return b

    def gap(lam):
        r=data(lam)[0]
        return r*(1+r)**d-lam

    l=F(72 if d==2 else 55)
    r=l+1
    need(gap(l)>0>gap(r),"bracket")
    for _ in range(190):
        m=(l+r)/2
        if gap(m)>0:
            l=m
        else:
            r=m
    lam=I(I.val(l).l,I.val(r).u)
    need(gap(F(lam.l,S))>0>gap(F(lam.u,S)),"final bracket")
    u,_,delta,_,_=data(lam)
    p=u/(1+u)
    C=delta-I.val(1)/(1+d*p)
    need(C.within("-.34","-.32"),"projection")
    return p


def phase(t,shift):
    x=t*shift
    re,im=I.val(1),I.val(0)
    for j in range(20,0,-1):
        re,im=1-x*im/j,x*re/j
    need(x.within("-1.2","1.2"),"phase range")
    err=I(-S//10**16,S//10**16)
    return re+err,im+err


def test(d,p,starting):
    q=p/(1+p)
    a=d*p
    v=F(215 if d==2 else 341,1000)
    need((d*p*p-1).l>v*S,"variance gap")
    need(2*M["exp_bound"](1+F(1,8)/v)<12,"Taylor seed")
    need((d+1)*(1+1/v)/4<F(17,4),"variance proxy")
    shift=F(11,250) if d==2 else F(73,500)
    need(((d+1)*q+shift).u<2*S and ((d+1)*(p-q)+shift).u<2*S,"mean shift")
    power=M["square"] if d==2 else M["cube"]
    outer=M["cube"] if d==2 else lambda x:M["square"](M["square"](x))
    start=F(13,4) if d==2 else F(15,4)
    steps=2 if d==2 else 1
    init=M["initial"](d,p,q,a)
    totals=[[I.val(0)]*3 for _ in range(3)]
    for j in range(8*H+1):
        t=I.val(F(j,H))
        X,Y=M["transforms"](t,p,q,init,power)
        if j>=start*H:
            for x,y in (X,Y):
                need((x*x+y*y).u<S*F(14,100)**2,"mesh")
        u,vv=M["mix"](q,outer(M["mix"](p,X,Y)),outer(X))
        co,si=phase(t,shift)
        wt=1 if j in (0,8*H) else 4 if j%2 else 2
        for idx,(c,s) in enumerate(((co,si),(I.val(1),I.val(0)),(co,-si))):
            re,im=u*c-vv*s,u*s+vv*c
            row=(re,t*im,-t*t*re)
            totals[idx]=[x+wt*y for x,y in zip(totals[idx],row)]
    need((a**steps).u*start<8*S and F(14,100)+F(2,H)<F(17,100),"seed")
    need(16*F(17,4)**2<F(21,5)**4 and F(31,5)**4<1600,"fourth moment")
    need(F(8*(8**2+8*8+12)*1600,180*H**4)<F(4,10**5),"Simpson error")
    w=F(17,100)**((d+1)*d**steps)
    need(a.u<F(202,100)*S and F(202,100)**3*w<F(1,2),"scale")
    need(2*(8*F(202,100))**3*w/3<F(4,10**6),"tail")
    err=I(-44*S//10**6,44*S//10**6)
    out=[]
    for idx,row in enumerate(totals):
        f,g,h=[x/(3*H)+err for x in row]
        det=f*h-g*g
        if idx==0 or (idx==1 and not starting):
            need(det.l>0,"positive sign")
        else:
            need(det.u<0,"negative sign")
        out.append(det.show())
    return out


def main():
    need(F(6,5)**21/factorial(21)<F(1,10**16),"phase remainder")
    ans={d:test(d,anchor(d),True) for d in (2,3)}
    ans["upper"]=test(3,I.val("0.67001"),False)
    print(json.dumps(ans))


if __name__=="__main__":
    main()
