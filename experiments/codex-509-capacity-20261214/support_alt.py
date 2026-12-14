"""Second replay of the support rectangles by endpoint tangents."""
from fractions import Fraction as Q
from pathlib import Path
from math import isqrt
from functools import lru_cache
S=1<<36
H=1<<50

def demand(cond):
    if not cond:
        raise ArithmeticError('dual certificate failed')

def ceil(q):
    return -(-q.numerator//q.denominator)

def upper(q):
    return Q(ceil(q*H),H)

def lower(q):
    return -upper(-q)

@lru_cache(None)
def core(t):
    demand(1<=t<=2)
    # Integrate the geometric series at one after substituting v = 1 - 1/t.
    v=1-1/t
    a=sum(v**i/i for i in range(1,61))
    return lower(a),upper(a + v**61/(61*(1-v)))

@lru_cache(None)
def logint(t):
    demand(0<t<=2)
    a=b=Q(0)
    while t<1:
        l,r=core(Q(2)); a-=r; b-=l
        t*=2
    l,r=core(t)
    return a+l,b+r

@lru_cache(None)
def ellup(t):
    # cos(2t) = 1 - 2 sin(t)^2, t in [0,1].
    d=t; u=t
    for n in range(1,11):
        d*=-t*t/((2*n+1)*(2*n))
        u+=d
    return -logint(lower(Q(28,25)-2*u*u))[0]/2

def node(q,k,p):
    # q,p use scale S; k uses H. Optimize a tangent coefficient
    # tau=sqrt((1-u)/u) by bisection in [0,2^40].
    lo,hi=0,1<<90
    for j in range(90):
        z=(lo+hi)//2
        if not z: break
        # 1+k(tau - 1/tau)/2 <= p q / (1-(1-q)/(1+tau^2))^2
        z2=z*z
        left=(2*z*H*H + k*(z2-H*H))*(z2*S+q*H*H)**2
        right=p*q*(z2+H*H)**2*2*z*H*H
        if left<=right: lo=z
        else: hi=z
    tau=Q(hi,H)
    v=1/(1+tau*tau)
    p,q,k=Q(p,S),Q(q,S),Q(k,H)
    # Replace sqrt(u(1-u)) by (tau*u+(1-u)/tau)/2,
    # tangent bound the negative rational term at v.
    A=p*q/(1-(1-q)*v)**2
    return upper((A*(1-q)*v*v + max(k/(2*tau),1+k*tau/2-A))/q)

def test(x,k,j,p,n):
    x0=Q(x,S)
    rhs=j-Q(p,S)*logint(1-x0)[0] + logint(x0/2)[1]/2
    y=node(x,k,p)
    while x<S:
        b=min(S,x+x//n)
        y1=node(b,k,p)
        rhs+=(y+y1)*Q(b-x,2*S)
        x,y=b,y1
    return -rhs

def verify():
    txt=(Path(__file__).resolve().parent/'support_check.py').read_text()
    rows=[tuple(map(int,row.split())) for row in txt.split('DATA="""')[1].split('"""')[0].strip().splitlines()]
    area=0
    margin=Q(1)
    for j,(a,b,l,r,p,n) in enumerate(rows):
        demand(S//1024<=a<b<=S//2 and 0<=l<r<=861*S//1024 and p>=0 and n in (8,32,128,512))
        for c,d,s,t,_,_ in rows[:j]:
            demand(c>=b or d<=a or s>=r or t<=l)
        area+=(b-a)*(r-l)
        e,f=ellup(Q(l,S)),ellup(Q(r,S))
        k=ceil((f-e)*S*H/(r-l))
        demand(k>=0)
        j=e-Q(k*l,H*S)
        margin=min(margin,test(a,k,j,p,n),test(b,k,j,p,n))
    demand(area==(S//2-S//1024)*(861*S//1024))
    demand(margin>Q(1,10**8))
    print('PASS', len(rows),'disjoint interiors covering whole domain, slack >',int(margin*10**10)/10**10)

if __name__=='__main__': verify()
