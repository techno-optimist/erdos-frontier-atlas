"""Alternative exact exterior certificate.
Only the center-log polynomial proposals and prescribed corrections are imported.
The acceptance test Taylor-expands the full corrected derivatives and uses
independent higher-order exponential series and dyadic roundoff bounds.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import runpy


source=runpy.run_path(str(Path(__file__).resolve().parent.parent/'ratio'/'exterior.py'))
S=2**192
K=64
J=36
r=7
errunit=Q(2**76,S)
FAC=[factorial(j) for j in range(K+2)]
CONTOUR=[(0,96),(1,96),(2,112),(4,156),(8,244),(12,329),(16,407),
         (20,484),(24,560),(28,640),(32,716)]
SECOND=[(4*j,v) for j,v in enumerate([39,39,49,62,75,88,101,114,127])]


def need(condition):
    if not condition:
        raise ValueError("alternative certificate failed")


def contour(t,second):
    table=SECOND if second else CONTOUR
    for (x,X),(y,Y) in zip(table,table[1:]):
        if x<=t<=y:
            return (X+(t-x)*(Y-X)/(y-x))/(16 if second else 100)
    raise ValueError(t)


def m(u,v):
    x,y=u
    a,b=v
    return x*a-y*b,x*b+y*a


def norm(w):
    return abs(w[0])+abs(w[1])


def conj(z):
    return z[0],-z[1]


def mod2(z):
    return z[0]**2+z[1]**2


def rounddiv(z,d):
    return ((z[0]+d//2)//d,(z[1]+d//2)//d)


def dnorm(p,i):
    return Q(sum(norm(p[j])*FAC[j]//FAC[j-i] for j in range(i,len(p))),S)


def euler(start,p):
    """Scale S nearest Gaussian integer recurrence through degree J.
    Sum j*||p_j|| <=32S, so each rounded recurrence error is below 2^76/S.
    """
    P=[(j*a,j*b) for j,(a,b) in enumerate(p) if j]
    v=[start]
    for j in range(1,J+1):
        x=y=0
        for i,(a,b) in enumerate(P[:j]):
            c,d=v[j-i-1]
            x+=a*c-b*d
            y+=a*d+b*c
        v.append(rounddiv((x,y),j*S))
    return v


def up(x):
    return -(-x.numerator//x.denominator)


def majorant(p):
    return 2**up(Q(3*sum(r**j*norm(w) for j,w in enumerate(p)),2*S))


def tail(i):
    return Q(2*(J+1)**i,r**(J+1))


def moment(Z,p,q,qden,d,R):
    # Taylor coefficients and Cauchy bounds for log-amplitude derivatives.
    if K*dnorm(p,1)+Q((K*(K-1)//2)*d,S)>32:
        return None
    width=Q(d,S)
    if width>Q(1,64) or max(dnorm(p,i) for i in range(4))>=1:
        return None
    if sum(r**j*norm(w) for j,w in enumerate(p))>2*S:
        return None
    xc,yc=1,0
    cden=1
    cap=[Q(0)]*5
    U=[[[0,0] for _ in range(J+1)] for a in range(5)]
    for k in range(K+1):
        e=[(k*x,k*y+(k*(k-1)//2)*d*(j==1)) for j,(x,y) in enumerate(p)]
        row=euler(rounddiv((S*xc,S*yc),cden),e)
        L=majorant(e)*R**k/FAC[k]
        for a in range(5):
            h=k**a
            cap[a]+=h*L
            for t,(x,y) in enumerate(row):
                U[a][t][0]+=h*x
                U[a][t][1]+=h*y
        XC,YC=m((xc,yc),(-Z[0],-Z[1]))
        for _ in range(k):
            XC,YC=m((XC,YC),q)
        xc,yc=XC,YC
        cden*=S*(k+1)*qden**k
    E={}
    lead=Q(abs(U[1][0][0])+abs(U[1][0][1]),S)
    for a in range(5):
        for i in range(min(3,4-a)+1):
            E[a,i]=(dnorm(U[a],i)+cap[a]*tail(i)
                    +errunit*(K+1)*K**a*(J+1)**(i+1)
                    +Q(2*(K+1)**(2*i+a)*8**(K+1),FAC[K+1]))
    slope=Q(max(map(abs,U[1][0])),S)+lead-E[1,0]
    if slope<=0:
        return None
    u=3*E[0,0]/slope
    # |D_z^m E| at logarithmic perturbations <= e^8 Touchard_m(8) < 2^52, m<=8.
    if u*2**52>=slope/4:
        return None
    low=3*slope/4
    def B(i,a):
        return E[a,i]+u*E[a+1,i]+u*u*2**52
    v=B(1,0)/low
    w=(B(2,0)+2*v*B(1,1)+v*v*B(0,2))/low
    j=(B(3,0)+3*v*B(2,1)+3*v*v*B(1,2)+v**3*B(0,3)+3*w*(B(1,1)+v*B(0,2)))/low
    return u,v,w,j


def root(a,b,q,qd,d,second):
    Z,p=source['propose'](q,qd,d,float((a+b)/2) if second else None)
    need(p[0]==(0,0) and len(p)==11)
    R=contour(a,second)
    if not 0<mod2(Z)<S*S*R*R:
        return None
    err=moment(Z,p,q,qd,d,R)
    if err is None:
        return None
    p0=dnorm(p,0)+err[0]
    if p0>=1 or mod2(Z)>=S*S*R*R*(1-p0)**2:
        return None
    if second:
        if mod2(Z)*(1-p0)**2<=S*S*contour(b,False)**2:
            return None
        u=p0+Q(d,S)
        if u>=1 or m(q,Z)[0]*(1-u)<=norm(Z)*qd*u:
            return None
    return Z,p,err


def surrogate(num,den,p,eps,third):
    # Main term is Im(-G''') when third=True, Re G'' otherwise, in v coordinates.
    h=3 if third else 2
    A=euler(rounddiv((num[0]*S,num[1]*S),den),p)
    size=Q(norm(num),den)
    n,x,y,w=(dnorm(p,i) for i in range(4))
    if n+eps[0]>=1 or x>32:
        return False
    # Exact remainder from the unknown logarithmic displacement and its derivatives.
    t,X,Y,W=eps
    H=(x*x+y) if h==2 else (x**3+3*x*y+w)
    M=(X*(2*x+X)+Y) if h==2 else (((x+X)**3-x**3)+3*(x*Y+X*(y+Y))+W)
    unc=size*(M+t*H)/(1-n-t)
    # Polynomial exp tail and all coefficient roundoff.
    unc+=size*majorant(p)*tail(h)+(J+1)**(h+1)*errunit
    real=[a for a,b in A] if h==2 else [-b for a,b in A]
    coefficients=[Q(real[j]*(FAC[j]//FAC[j-h]),S) for j in range(h,J+1)]
    return coefficients,unc


def corrected(model,q,qd,d,third,first=None):
    if not model:
        return False
    dt=Q(d,S)
    h=3 if third else 2
    lift=source['RECIP'] if third else source['COS']
    coefficients,unc=model
    if third:
        if not first:
            return False
        coeff1,e1=first
        unc+=Q(10,9)*e1
        coefficients=[c-Q(10,9)*u for c,u in zip(coefficients,coeff1)]
    power=(1,0)
    for j,c in enumerate(lift,1):
        if j==1: power=q
        else: power=m(power,q)
        # Real signed Taylor expansion of cos on the arc with exact remainder.
        for i in range(6):
            u=[power[0],-power[1],-power[0],power[1]][i%4]
            coefficients[i]+=Q(c*u*j**i,100*qd**j*FAC[i])*dt**(i+h)
        unc+=Q(abs(c)*j**6,100*FAC[6])*dt**(6+h)
    gap=coefficients[0]-sum(map(abs,coefficients[1:]))-unc
    return gap>0


def check(a,b):
    t=(a+b)/2
    g,h=t.as_integer_ratio()
    q=(g*g-h*h,-2*g*h)
    qd=g*g+h*h
    d=up(S*(b-a)/(1+a*a))
    if d>S//64:
        return False
    R=root(a,b,q,qd,d,True)
    if not R:
        return False
    z,p,e=R
    t=m(q,z)
    v=[(-x,-y-d*(j==1)) for j,(x,y) in enumerate(p)]
    second=surrogate((2*qd*S*t[0],-2*qd*S*t[1]),mod2(t),v,e,True)
    R=root(a,b,q,qd,d,False)
    if not R:
        return False
    w,p1,e1=R
    first=surrogate((S*w[0],-S*w[1]),mod2(w),[(-x,-y) for x,y in p1],e1,True)
    if not corrected(second,q,qd,d,True,first):
        return False
    v=[(x-a,y-b) for (x,y),(a,b) in zip(p1,p)]
    ratio=surrogate(m(w,conj(z)),mod2(z),v,[x+y for x,y in zip(e1,e)],False)
    return corrected(ratio,q,qd,d,False)


def cover(a,b,depth=0):
    if check(a,b):
        return 1
    need(depth<18)
    t=(a+b)/2
    return cover(a,t,depth+1)+cover(t,b,depth+1)


def main():
    need(source['S']==S)
    total=0
    for (a,_),(b,_) in zip(CONTOUR,CONTOUR[1:]):
        n=cover(Q(a),Q(b))
        print('alternative',a,b,n,flush=True)
        total+=n
    print('PASS alternate corrected inequalities',total,flush=True)


if __name__=='__main__':
    main()
