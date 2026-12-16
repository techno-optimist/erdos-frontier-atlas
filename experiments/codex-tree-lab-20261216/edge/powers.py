"""Exact cubic comparison for the sharp ternary exponent. Python 3.9+."""
from fractions import Fraction as Q
from pathlib import Path
import runpy
import json

base=runpy.run_path(str(Path(__file__).resolve().with_name("cubic.py")))
I,ln,log_one,interval_test=(base[k] for k in ("I","ln","log_one","interval_test"))


def need(ok,why):
    if not ok:
        raise ArithmeticError(why)


def prove(p):
    h0=ln(1/(1-p))
    H0=3*h0
    s=ln(I(3))/ln(1/p)
    lam=p/(1-p).square().square()
    c=(s*(1-p)/p-1/(p*H0)-1/h0)/(3+1/p)
    D,E=Q('0.01'),Q('0.03')
    U=(3-s)/(3*p.square())
    V=(s-2)/(3*p.square()*p)
    need(2<s.lo and s.hi<3,"power range")
    need(55<lam.lo and lam.hi<60,"activity")
    need(-Q('.002')<c.lo and c.hi<Q('.002'),"slope")
    need(3<H0.lo and H0.hi<4,"log bracket")
    need((U+V/100).hi<1,"small polynomial")
    need(log_one(Q(6000)).lo>8 and log_one(Q(6000)).hi<9,"tail log")
    need((1+3*c*I(-2,0)-E*I(-Q(4,3),0).square()).lo>Q('.9'),"small Q")
    need(h0.hi<Q(4,3),"small argument")
    need((12*D*(1-c*H0+D*H0.square())-(2*c-4*D*H0).square()).lo>0,"monotonicity")

    # Negative discriminants for parts m=1,2 and all m=4+j with j>=0.
    R=D*H0.square()+E*h0.square()
    A=c-2*D*H0
    B=-3*c-2*E*h0
    def margin(m):
        return 4*(m*m*D+E)*R-(m*A+B).square()
    need(all(margin(m).lo>0 for m in (1,2,4)), "degree margins")
    need((32*D*R-2*A*(4*A+B)).lo>0 and (4*D*R-A.square()).lo>0,"unbounded degree")

    def f(y):
        return y*(1+c*(y-H0)+D*(y-H0).square())

    def outer(l,r):
        t=I(l,r)
        h=ln(1/(1-t))
        H=log_one(max(1,lam.hi*(1-l)/l))
        P=h*(1+3*c*(h-h0)-E*(h-h0).square())
        return (P-r*r*(U+V*r)*f(H)).lo

    def middle(l,r):
        t=I(l,r)
        h=ln(1/(1-t))
        H=ln(lam*(1-t)/t)
        slope=1+3*c*(2*h-h0)-E*(h-h0)*(3*h-h0)
        curve=6*c-E*(6*h-4*h0)
        first=1+c*(2*H-H0)+D*(H-H0)*(3*H-H0)
        second=2*c+D*(6*H-4*H0)
        return (slope+curve-(2*U+6*V*t)*(1-t).square()*f(H)
                +(U*(3-2*t)+V*t*(5-4*t))*first-(U+V*t)*second).lo

    cuts=list(map(Q,("0.01","0.6","0.8","0.985")))
    return [interval_test(fn,l,r) for fn,l,r in zip((outer,middle,outer),cuts,cuts[1:])]


def ceilings():
    for d,l,u in [(2,".7071",".7072"),(3,".5773",".5774"),(4,".5",".5")]:
        p=I(l,u)
        need(d*p.lo**2<=1<=d*p.hi**2,"critical bracket")
        gamma=2*d*(1-p)*ln(1/(1-p))/(1+d*p)
        need(0<gamma.lo<=gamma.hi<1,"concavity")
    need((2*ln(I(2))*ln(I(5))/(1+Q(8,5))).hi<1,"binary through p=.8")
    return 3


if __name__=="__main__":
    print(json.dumps({"degree_caps":ceilings(),"shifted":prove(I(".66869",".66870")),
                      "centered":prove(I(".67033",".67034"))}))
