"""An exact lower bound for the subcubic mean ratio at activity 127."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path
import json
from math import factorial


def need(ok,why):
    if not ok:
        raise ArithmeticError(why)


log_pair=run_path(str(Path(__file__).with_name("annuli.py")))["log_bounds"]
L=F(127)
q=L/(1+L)
goal=F(9125,10000)
N=12
rows=[
    [-789694,-512156,-235418,-123406,-12195,36189,83539,130088,
     175729,117340,58152,-1837,-71794],
    [7993200,7981905,7273835,6564965,5855294,5144824,4433554,
     3721484,3008614,2294944,1330392,109801,-1746299],
    [-803502,-310787,-174704,-39420,-6638,-815,-8793,-17571,
     -27149,-37527,-48705,-61269,-270857],
    [483760,-30258,-848222,-1666985,-2486548,-3306912,-4128350,
     -5032160,-6039164,-7162844,-8456672,-10387380,-13002139],
]
low=1+L/(1+L)**2
high=1+L
a,A=log_pair(low)
b,B=log_pair(high)
gap=b-A


def pair(g,x):
    j=x*N/q
    need(0<=j<=N,"probability")
    k=min(N-1,j//1)
    return [(r[k]+(j-k)*(r[k+1]-r[k]))/10**7 for r in rows[2*g:2*g+2]]


def floor_product(s,x,y):
    return min(s*x,s*y)


def check(X,g,same,left,right,root=False):
    # Every child tuple is (gain, coefficient, log offset).
    # For positive coefficient its normalized height is
    # (coefficient * H - log(offset))/(b-a). For zero the offset is y itself.
    moving=[(j,k,*log_pair(r)) if k else (j,k,r,r) for j,k,r in same]
    outgoing=(0,0) if root else pair(g,X)
    f=outgoing[1]-outgoing[0]

    def endpoint(t):
        x=t*(1-X)
        h,h1=log_pair(1/(1-t))
        H,H1=log_pair(L*(1-t)/t)
        J=x-g*goal-outgoing[0]-max(f*(h-A)/(B-a),f*(h1-a)/gap)
        slopes=[]
        for j,k,r,r1 in moving:
            u,v=pair(j,x)
            # Parent t guarantees a true normalized child height in [0,1].
            y0=max(0,k*H-r1)/(B-a) if k else r
            y1=(k*H1-r)/gap if k else r
            need(0<=y0<=y1,"nonnegative height")
            J+=u+floor_product(v-u,y0,y1)
            slopes.append(k*(v-u))
        return J,H,H1,slopes

    lo,hi=L/(L+right),L/(L+left)
    stack=[(lo,hi,endpoint(lo),endpoint(hi),0)]
    count=deep=0
    while stack:
        u,v,E,F1,d=stack.pop()
        J0,H0,H01,s=E
        J1,H1,H11,t=F1
        m=1/(1-v)**2
        M=max(m,1/u**2)
        curv=sum(max(abs(x),abs(y)) for x,y in zip(s,t))
        mix=sum(abs(x-y) for x,y in zip(s,t))
        err=((v-u)**2/8*(m*abs(f)+M*curv)+(H01-H1)/4*mix)/gap
        if min(J0,J1)>=err:
            count+=1
            deep=max(deep,d)
            continue
        need(d<38,("unresolved",X,g,same,u,v))
        w=(u+v)/2
        W=endpoint(w)
        stack.extend([(u,w,E,W,d+1),(w,v,W,F1,d+1)])
    return count,deep


def parameters():
    p0=F(".77970")
    p1=F(".81450")
    need(p1/(1-p1)**3>L,"activity interval")
    need(F("1.5594254")**1000>2**641 and
         (2*p1)**1000<2**704,"run powers")
    need(log_pair(F(2))[1]<F(".7") and
         log_pair(1/(1-p1))[1]<F("1.7") and
         2*F(".7")*F("1.7")<1+2*p0,"power comparison")
    # Bounds at depth 64 for the parameter derivative calculation.
    x=12/(2*p0)**64
    need(x<F(1,512) and 64*x/p0<F(".04"),"starting arguments")
    need(p1/(1+p1)<F(".45") and (2*p0)**2>F("2.43"),"q and scale")
    need(F(".45")+F(1,512)<F(".46") and
         1+F(".04")+F(34,512)<F("1.11"),"auxiliary variable")
    need((2+F(".46")**2)/F("2.43")<1 and
         2/p0+(68+2*F(".46")*F("1.11"))/F("2.43")<32,
         "normalized remainders")
    need(12*F(11,250)<F(3,5) and
         F(3,5)**21/factorial(21)<F(2,2**46),"phase")
    a=F("1.63")
    w=F(4,25)**12
    need(2*p1<a and F(35,8)*a**2<12 and a**3*w<F(1,2),"annuli")
    err=F(2,10**6)
    need(2*(12*a)**3*w/3<err,"integral tails")
    for h in (F(0),p1-p0):
        need(F(".60928")-2*err-5*h>F(".43"),"density")
        need(F(".00323")+2*err<F(".00324") and
             F(".000235")-2*err>F(".00023"),"initial derivatives")
        need(F(".43")*(F(".00023")+2*h)>(F(".00324")+4*h)**2,
             "curvature")


def verify():
    parameters()
    need(33*3**33>10**16 and gap>0,"logarithm enclosure")
    need(len(rows)==4,"four rows")
    for r in rows:
        need(len(r)==N+1 and all(type(k) is int for k in r),"integer knots")
        need(all(2*y>=x+z for x,y,z in zip(r,r[1:],r[2:])),"concavity")
    need(q>goal,"singleton")
    calls=[]
    for i in range(N+1):
        X=i*q/N
        need(q*(1-X)-goal>=pair(1,X)[1],"leaf")
        for j in (0,1):
            calls.append(check(X,1-j,[(j,F(1),low)],low,high))
            calls.append(check(X,1-j,[(j,F(1,2),low)]*2,low**2,high**2))
            # For unlike gains, one height is fixed at the lower or upper end.
            for z in (low,high):
                const=F(0) if z==low else F(1)
                calls.append(check(X,0,[(j,F(0),const),(1-j,F(1),z*low)],
                                   z*low,z*high))
    regular=sum(n for n,_ in calls)
    for j in (0,1):
        calls.append(check(F(0),1-j,[(j,F(1),low)],low,high,True))
    return dict(nonroot=regular,root=sum(n for n,_ in calls)-regular,
                depth=max(d for _,d in calls),goal=str(goal),activity=str(L))


if __name__=="__main__":
    print(json.dumps(verify()))
