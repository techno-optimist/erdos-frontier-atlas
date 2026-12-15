"""An eightfold lift with vanishing middle coefficient. Run after near.py."""
from pathlib import Path
from runpy import run_path

source = Path(__file__).with_name("near.py")
base = run_path(str(source))
F, S, C, I, box, power, check, upper, log, shape, factor, exponential, seeds = (
    base[name] for name in ("F","S","C","I","box","power","check","upper",
                            "log","shape","factor","exponential","seeds"))

def norm(t):
    return t.x*t.x+t.y*t.y


def rows(V, nr):
    return [[z.x for z in row] for row in V] + [[z.y for z in row] for row in V[nr:]]


def vec(V, nr):
    return [z.x for z in V] + [z.y for z in V[nr:]]


def selfmode(q):
    f, T = shape(q, setup_only=True)
    a = (q-1)//2
    # Pick a square root at each critical point. One real row per point.
    r=2 if q%2 else 3
    Z = T[:r]+[z for t in T[r:] for z in (t,t.conj())]
    def sqrt(x):
        check(x.a>0)
        from math import isqrt
        return I(isqrt(S*x.a),isqrt(S*x.b)+1)
    def root(t):
        if t.y.a == 0 == t.y.b:
            return C(sqrt(t.x)) if t.x.a>0 else C(0,sqrt(-t.x))
        u = sqrt((sqrt(norm(t))+t.x)/2)
        return C(u,t.y/(2*u))
    V = [[root(t)*power(t,j) for j in range(q//2)] for t in Z]
    d,_=factor([[z.x for z in r]+[-z.y for z in (r if q%2 else r[1:])] for r in V])
    check(d.a*d.b>0)
    print("self-mode determinant",d)


def eighth():
    f, T = shape(8, setup_only=True)
    g = f[0]
    check(g.a>0)
    K = [56*power(t,8)+2*f[1]*power(t,2)+6*f[2]*power(t,3) for t in T]
    J = [3*k+336*power(t,8)+6*f[2]*power(t,3) for k,t in zip(K,T)]
    H = {}
    solve = {}
    L = {}
    N = {}
    def jet(i, z, c, d, lead):
        p = box(F(i,7))
        lo = p*lead
        hi = box(0)
        if d == 2:
            lo *= p
        for j in range(1,5):
            if j<4:
                lo += power(z,j)*c[j-1]*(j+p)*((j+p) if d==2 else 1)
            hi += power(z,j)*c[j+2]*(j-p)*((j-p) if d==2 else 1)
        return lo,hi
    R = {}
    for i in (1,2,3):
        p = box(F(i,7))
        H[i]=[exponential(-p*log(norm(t))) for t in T]
        M=[[power(t,j) for j in range(1,4)]+[power(t,j).conj()*h for j in range(1,5)]
           for t,h in zip(T,H[i])]
        _,solve[i]=factor(rows(M,3))
        R[i]=solve[i]([-1]*5+[0]*2)
        for b,t in enumerate(T):
            L[i,b],N[i,b] = jet(i,t,R[i],1,1)
    _,average = factor([[power(t,j).x for j in range(1,5)]+[box(-1)] for t in T])
    def third(triple):
        values=[box(0) for _ in T]
        i,j,k = triple
        for _ in range(3):
            rhs=[-N[j,b]*N[k,b]/(2*K[b]*t)
                 + H[i][b]*(L[j,b]*L[k,b]*t/(2*K[b])).conj()
                 for b,t in enumerate(T)]
            coeff=solve[i](vec(rhs,3))
            for b,t in enumerate(T):
                x,y=jet(i,t,coeff,1,0)
                u,v=jet(i,t,R[i],2,1)
                r=K[b]
                z=(-x*N[i,b]+y*L[i,b])/r
                z-= (t*u*L[j,b]*L[k,b]+v*N[j,b]*N[k,b]/t)/(2*r*r)
                z+= J[b]*(t*L[i,b]*L[j,b]*L[k,b]+N[i,b]*N[j,b]*N[k,b]/t)/(6*r*r*r)
                values[b]-=z.x
            i,j,k=j,k,i
        return average(values)[3:]
    m1,h1=third((1,3,3))
    m2,h2=third((2,2,3))
    print("m,h triples",m1,h1,m2,h2)
    d1,d2,d3=100,-29,-16
    a,b,c=F(-23013813,32000),F(551827,800),F(-329507,1600)
    w1=d1*c*c+2*a*c*d3
    w2=2*b*c*d2+b*b*d3
    m = -g*(w1*m1+w2*m2)
    h = -g*(w1*h1+w2*h2)
    print("conjugate slope",m,h,"ratio",m/h)
    check(h.b<0)
    check((m/h).a>60*S and (m/h).b<80*S)
    response=average([box(t) for t in (-1,6,-1,-1,-1)])
    print("level response",response[3])
    check(response[3].b<-200*S)

if __name__=="__main__":
    for degree in seeds:
        selfmode(degree)
    eighth()
