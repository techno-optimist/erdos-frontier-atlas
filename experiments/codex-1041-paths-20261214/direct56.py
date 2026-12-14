"""Independent 49-dimensional real critical-level check for the 56 seed."""
from pathlib import Path
from runpy import run_path
from math import factorial
lib = run_path(str(Path(__file__).with_name('multipliers.py')))
F,S,C,I,box,check,upper,shape,power,factor,norm = [lib[s] for s in
    ('F','S','C','I','box','check','upper','shape','power','factor','norm')]

def roots(T):
    # Check each approximate seventh root o by comparing (o+w)^7−T
    # with the linear term for |w|=10^-25. Higher terms cost <3^7 |w|².
    out = []
    def mid(x):
        v=(x.a+x.b)//2
        return I(v,v)
    for t,(x,y) in zip(T,[(802,386),(621,0),(1008,0),(931,336),(990,171)]):
        start=C(F(x,1000),F(y,1000))
        for k in range(7):
            o=start
            for _ in range(5):
                u=(o*6+t/power(o,6))/7
                o=C(mid(u.x),mid(u.y))
            q=power(o,7)-t
            check(norm(o).b<4*S and 16*norm(power(o,6)*7).a>S)
            check(8*10**25*(upper(q.x)+upper(q.y))<S)
            w=S//10**25+1
            out.append(o+C(I(-w,w),I(-w,w)))
            start=start*C(F(623,1000),F(782,1000))
    out += [z.conj() for z in out[-14:]]
    check(len(out)==49)
    for i,z in enumerate(out):
        check(all(norm(z-t).a>0 for t in out[:i]))
    return out

def verify():
    f,T=shape(8, setup_only=True)
    z=roots(T)
    cols=[(j,k) for j in range(4,29) for k in ([C(1)] if j in [7,28] else [C(1),C(0,1)])]
    M=[[(k*power(t,j)).x for j,k in cols]+[box(-1)] for t in z]
    # Left preconditioner. Any rational matrix suffices provided BM is invertible.
    n=len(M)
    def mid(a):
        t=(a.a+a.b)//2
        return I(t,t)
    W=[[mid(v) for v in row]+[box(int(i==j)) for j in range(n)] for i,row in enumerate(M)]
    for i in range(n):
        k=max(range(i,n),key=lambda j:upper(W[j][i]))
        W[i],W[k]=W[k],W[i]
        W[i]=[mid(v/W[i][i]) for v in W[i]]
        for k in range(n):
            if k!=i:
                W[k]=[mid(u-W[k][i]*v) for u,v in zip(W[k],W[i])]
    def product(y):
        return [sum(v*w for v,w in zip(row[n:],y)) for row in W]
    _,preconditioned=factor([list(row) for row in zip(*(product(y) for y in zip(*M)))])
    def apply(y):
        check(len(y)==n)
        return preconditioned(product(y))
    def solve(y):
        B=[C(0)]*29
        v=apply(y)
        for u,(j,k) in zip(v,cols):
            B[j]+=k*u
        return B,v[-1]
    Q=[C(0)]*57
    for j,w in zip([7,14,21,56],f+[box(1)]):
        Q[j]=C(0,w)
    def val(P,t,k=0):
        value=C(0)
        for j in range(len(P)-1,k-1,-1):
            value=value*t+P[j]*(factorial(j)//factorial(j-k))
        return value
    def audit(x):
        P,h=solve([-val(x,t).x for t in z])
        P[:4]=x
        B,h2=solve([(power(val(P,t,1),2)/(2*val(Q,t,2))).x for t in z])
        rhs=[]
        for t in z:
            L=-val(P,t,1)/val(Q,t,2)
            rhs.append(-(val(B,t,1)*L+val(P,t,2)*L*L/2+val(Q,t,3)*L*L*L/6).x)
        D,h3=solve(rhs)
        check(all(u.a<=0<=u.b for u in (h,h2,P[-1].x,B[-1].x)))
        print('Cubic M,h',D[-1].x,h3)
        return D[-1].x,h3
    m1,h1=audit([C(x) for x in [0,1,0,1]])
    m2,h2=audit([C(x) for x in [0,0,1,1]])
    a,b,c=F(-23013813,32000),F(551827,800),F(-329507,1600)
    d,e,l=100,-29,-16
    w=d*c*c+2*a*c*l
    v=2*b*c*e+b*b*l
    m,h=-f[0]*(w*m1+v*m2),-f[0]*(w*h1+v*h2)
    print('Direct M,h,ratio',m,h,m/h)
    check(-1629559*S<h.a and h.b<-1629543*S)
    check(10000*(m/h).a>679797*S and 10000*(m/h).b<679808*S)
    B,H=solve([6 if j//7==1 else -1 for j in range(49)])
    print('Response',B[-1].x,H)
    check(H.a<=0<=H.b)
    check(-219*S<B[-1].x.a and 100*B[-1].x.b<-21879*S)
if __name__=='__main__':
    verify()
