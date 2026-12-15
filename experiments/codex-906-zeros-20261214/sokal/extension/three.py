"""3 comparison tests supplied as independent checks."""
from pathlib import Path
from fractions import Fraction as F
import runpy
from math import factorial


here=Path(__file__).resolve().parent
A=runpy.run_path(str(here/'alternate.py'))
S=A['S']
TUPLE=(-31093,-42842,-47397,-44253,-40374,-15166,-55850,12652,-41526,8156,-54153,55250,-54873,300,8205,-3671,-5283,-9128,8040,-12434,28837,-37145,29563,-30786,40846,-35439,29796,-28214,29873,-26401,26491,-16937,14543,-13387,15986,-10652,10058,-1619,463,3684,-2406,6878,-5475,10337,-9285,12650,-10678,12673,-10934,12762,-10480,11055,-9206,8969,-7154,6062,-4557,3180,-2123,532,-22,-1777,1776,-3210,2550,-3670,2776,-3570,2401,-2692,1327,-1223,)
L=F(3)
need=A['need']


def test(a,b):
    s=(a+b)/2
    g,h=s.as_integer_ratio()
    q=(g*g-h*h,-2*g*h)
    qd=g*g+h*h
    d=A['up'](S*(b-a)/(1+a*a))
    if d>S//64:
        return False
    m=A['m']
    R=A['root'](a,b,q,qd,d,True)
    if not R:
        return False
    z,p,e=R
    t=m(q,z)
    v=[(-x,-y-d*(j==1)) for j,(x,y) in enumerate(p)]
    second=A['surrogate']((2*qd*S*t[0],-2*qd*S*t[1]),A['mod2'](t),v,e,True)
    R=A['root'](a,b,q,qd,d,False)
    if not R:
        return False
    w,p1,e1=R
    first=A['surrogate']((S*w[0],-S*w[1]),A['mod2'](w),[(-x,-y) for x,y in p1],e1,True)
    if not first or not second:
        return False
    c=[y-L*x for x,y in zip(first[0],second[0])]
    err=L*first[1]+second[1]
    u=(1,0)
    vd=1
    dt=F(d,S)
    for j,r in enumerate(TUPLE,1):
        u=m(u,q)
        vd*=qd
        for i in range(8):
            c[i]+=F(r*[u[0],-u[1],-u[0],u[1]][i%4]*j**i,10000*vd*factorial(i))*dt**(i+3)
        err+=F(abs(r)*j**8,10000*factorial(8))*dt**11
    return c[0]>sum(map(abs,c[1:]))+err


def cover(a,b,l=0):
    if test(a,b):
        return 1
    if l>15:
        raise ValueError((a,b))
    t=(a+b)/2
    return cover(a,t,l+1)+cover(t,b,l+1)


def large():
    total=0
    table=A['CONTOUR']
    for (a,_),(b,_) in zip(table,table[1:]):
        n=cover(F(a),F(b))
        total+=n
        print(a,b,n,flush=True)
    print('lower 3 exterior pass',total,flush=True)


def series():
    p=(here/'three.cpp').read_text().split('trig[]={')[1].split('}')[0]
    need(tuple(map(int,p.strip(',').split(',')))==TUPLE)
    N=len(TUPLE)
    helper=runpy.run_path(str(here/'controls.py'))
    z=helper['lagrange'](1,N)
    y=helper['lagrange'](2,N)
    x=[F(1)]
    for j in range(1,N+1):
        x.append(-sum(x[i]*z[j-i] for i in range(j)))
    need([j for j in range(1,N+1) if L*x[j]<y[j]]==[1,2,3,4,5,6,7,9,11,13,22,24,26])
    need(all(L*x[j]!=y[j] for j in range(1,N+1)))
    need([j for j in range(1,N+1) if 2*x[j]<y[j]]==[1,2,3,7])
    need(all(2*x[j]!=y[j] for j in range(1,N+1)))
    for i in range(1,N+1):
        S=sum(x[:i+1])
        T=sum(y[:i+1])
        need(S>0 and (3*T==5*S if i==1 else 3*T>5*S))
        need(T>2*S if i>=2 else T<2*S)
        need(2*T>5*S if i>=3 else 2*T<5*S)
        need(T>3*S if i>=7 else T<3*S)
    weight=[j*(2*x[j]-y[j]) for j in range(1,N+1)]
    need(all(sum(weight[:j])<0 for j in range(1,N+1)))
    need(sum(min(u,0) for u in weight)==-F(647687,466560))
    print("exact comparison through",N,flush=True)


if __name__=='__main__':

    large()
    series()
