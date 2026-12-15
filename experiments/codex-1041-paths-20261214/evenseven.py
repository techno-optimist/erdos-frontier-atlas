"""Additional exact checks for the sevenfold lift on even inputs."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from runpy import run_path

lib = run_path(str(Path(__file__).with_name("sevenfold.py")))
S,I,C,box,upper,norm,check,factor,seed,mode,expansion,evaluate,PI,cosine_sinc = (
    lib[name] for name in ("S","I","C","box","upper","norm","check","factor",
                           "seed","mode","expansion","evaluate","PI","cosine_sinc")
)


def root(x):
    check(x.a>0)
    return I(isqrt(x.a*S),isqrt(x.b*S)+1)


def alternating(Z):
    r,s,z,_,d = Z
    u = root((root(norm(z))+z.x)/2)
    w = C(u,1/(2*u))
    v = [w,w*z,w*z*z]
    factor([[box(1),s.x,s.x*s.x],
            [box(1),d.x,d.x*d.x],
            [t.x for t in v]])
    factor([[box(1),r.x,r.x*r.x],
            [t.y for t in v],
            [box(1),3*d.x,5*d.x*d.x]])
    print("PASS alternating mode")


def odd_part(h):
    def Z(p):
        c,s = cosine_sinc(2*PI*p)
        return 4*PI*s/h(p)
    maximum = 0
    N = 512
    for j in range(N):
        # t = 2 pi p runs from 0 to pi/2.
        p = I(j*S//(4*N),(j+1)*S//(4*N))
        o = (Z(p)-Z(box(F(1,2))-p))/2
        approx = box(0)
        for k,a in ((1,1160),(3,60),(5,25),(7,15)):
            t = k*p
            while 2*t.a>=S:
                t -= box(1)
            approx += a*cosine_sinc(2*PI*t)[0]/100
        maximum = max(maximum,upper(o-approx))
    print('Maximum interval bound for odd part error',maximum/S)
    check(maximum*100<30*S)


def small(n,h):
    m = 2*n
    def trig(j):
        i = j%m
        if i>n:
            i -= m
        t = i*PI/n
        c,s = cosine_sinc(t)
        return c,t*s
    H = [box(F(k,m))*h(box(F(k,m))) for k in range(1,n)]
    K = [2*sum(trig(2*j*k)[1]/x for k,x in enumerate(H,1))/m for j in range(n)]
    kappa = 1/root(box(3))
    for i,t,tie in ((0,-1,n-2),(0,0,None),(1,0,n-2),(1,1,0)):
        V = [trig(t-2*j)[0] for j in range(n)]
        A,B,E = K[1],-K[i+1],-K[i+2]
        D = A+E-B
        check(D.a>4*S)
        a = (V[-1]-V[i+1])/(D+kappa)
        b = (V[i]-V[-1])/(D-kappa)
        for j in range(n-1):
            if j in (i,i+1):
                continue
            Y = (V[j]-V[i]
                 +(kappa-B+K[j-i]-K[j+1])*a
                 +(A-B+K[j-i-1]-K[j+1])*b)
            if j==tie:
                check(Y.a<=0<=Y.b)
            else:
                check(Y.b<0)
    print('PASS endpoint signs for m =',m)


if __name__=='__main__':
    data = seed()
    alternating(data)
    rows = mode(data)
    A = expansion(rows,range(6),range(6),2)
    B = expansion(rows,[0,1,2,3,4,6],range(6),1)
    def symbol(p):
        return evaluate(A,p)/evaluate(B,p)
    odd_part(symbol)
    for n in range(7,16):
        small(n,symbol)
