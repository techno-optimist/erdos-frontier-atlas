"""Checks for higher differences of the graph logarithms."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from profile import F, S, UNIT, c, words, Ai0, beta, mul, scale, plus, minus, profile

def lowword(lo,hi):
    # The H_2 contribution before multiplying back Ai(0).
    if lo>=32*S:
        return (0,0)
    end=min(hi,32*S)
    al,Al,Bl=c.endpoint(lo,beta)
    ah,Ah,Bh=c.endpoint(end,beta)
    a=al[0],ah[1]
    y=scale(plus(mul(mul(a,a),(Ah[0],Al[1])),mul(a,(Bh[0],Bl[1]))),2)
    if hi>end:
        return min(0,y[0]),max(0,y[1])
    return y

def profiles(l,r):
    total=(-S//10**10,S//10**10)
    # Compute all terms shared with t^2 psi and the derivatives of B.
    f,g,h=profile(l,r)
    value=(0,0)
    for gl,gh,w in words:
        low=S*gl**3*r.denominator**2//(UNIT**3*9*r.numerator**2)
        high=1+S*gh**3*l.denominator**2//(UNIT**3*9*l.numerator**2)
        total=plus(total,scale(lowword(low,high),w.numerator,w.denominator))
        value=plus(value,scale(c.pair(low,high,beta)[0],w.numerator,w.denominator))
    value=plus(value,(-S//10**10,S//10**10))
    tH=mul(Ai0,total)
    t2psi=scale(mul(Ai0,value),-1,3)
    tK=minus(scale(tH,5,2),scale(t2psi,3,2))
    t2chi=plus(f,scale(g,3,2))
    t3dchi=plus(plus(scale(f,-2),scale(g,-1,2)),scale(h,3,2))
    tK2=minus(scale(tK,7,4),scale(t2chi,3,4))
    tK3=minus(minus(scale(tK2,3,2),scale(t2chi,5,4)),scale(t3dchi,3,8))
    return tK2,tK3

def run():
    c.check_truncation()
    def visit(l,r,j=0):
        if profiles(l,r)[0][0]>0:return 1
        c.need(j<24)
        t=(l+r)/2
        return visit(l,t,j+1)+visit(t,r,j+1)
    print("positive order two cells",visit(F("0.438"),F("1.5")))
    t=F("0.49")
    u,v=profiles(t,t)[1]
    c.need(-112*S<100*u<=100*v<-110*S)
    print("order three obstruction -1.12 < t K3(t) < -1.10 at 0.49")
if __name__=="__main__":
    run()
