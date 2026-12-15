"""Exact interval checks for a fourteenfold lift."""
from fractions import Fraction as F
from math import factorial, isqrt
from itertools import combinations
from pathlib import Path
from runpy import run_path

even=run_path(str(Path(__file__).with_name("evenseven.py")))
lib=even["lib"]
S,I,C,box,upper,norm,check,factor,log,PI,cosine_sinc=(
    lib[name] for name in ("S","I","C","box","upper","norm","check","factor",
                           "log","PI","cosine_sinc")
)

small=even["small"]
exp=lib["library"]["exponential"]

CENTER=[11313708792787,-85034602610530,245431240867925,-120231555904282,
        -338404976610325,-69673543096520,42568241751726,83274584362795,
        -98327341231626,42939869566291,-47782638033781,99986820711743,
        26297286387703,103019832569909,76608271081187,55558106937495,
        15119780287516]


def unpack(x):
    return (x[:5]+[box(F(242,100))],
            [C(t) for t in x[5:8]]+[C(*x[j:j+2]) for j in range(8,16,2)]+[C(x[-1])])


def powers(t):
    p=[C(1)]
    for _ in range(14):
        p.append(p[-1]*t)
    return p


def profile(f,p):
    def value(k):
        return sum(x*p[j-k]*(factorial(j)//factorial(j-k))
                   for j,x in list(enumerate(f,1))+[(14,1)] if j>=k)
    return [value(k) for k in range(5)]


def equations(x):
    f,T=unpack(x)
    y,J=[],[]
    for j,t in enumerate(T):
        index=j+5 if j<3 else 8+(j-3)*2
        pair=3<=j<7
        p=powers(t)
        a,b,c,d,_=profile(f,p)
        def add(v,df,dt,imag=False):
            row=df+[C(0)]*12
            row[index]=dt
            if pair:row[index+1]=C(0,1)*dt
            J.append([(z.y if imag else z.x) for z in row])
            y.append(v.y if imag else v.x)
        db=[i*p[i-1] for i in range(1,6)]
        add(b,db,c)
        if pair:
            add(b,db,c,True)
            add(a,p[1:6],b,True)
        if j==7:
            add(c,[C(0)]+[i*(i-1)*p[i-2] for i in range(2,6)],d)
    return y,J


def seed():
    X=[box(F(x,10**14)) for x in CENTER]
    for tol in (11,15,19):
        R=box(F(1,10**tol)).b
        y=equations(X)[0]
        J=equations([x+I(-R,R) for x in X])[1]
        delta=factor(J)[1]([-v for v in y])
        check(max(upper(v) for v in delta)<R)
        bounds=[x+v for x,v in zip(X,delta)]
        X=[I((v.a+v.b)//2,(v.a+v.b)//2) for v in bounds]
    f,T=unpack(bounds)
    print('root intervals',max(v.b-v.a for v in bounds)/S)
    check(f[0].a>0 and T[0].x.b<0<T[-1].x.a<T[-1].x.b<T[1].x.a<T[1].x.b<T[2].x.a)
    check(all(t.y.a>0 for t in T[3:7]))
    check(all(norm(t-v).a>0 for j,t in enumerate(T) for v in T[:j]))
    check(profile(f,powers(T[-1]))[3].x.a>0)
    return f,T


def root(x):
    check(x.a>0)
    return I(isqrt(x.a*S),isqrt(x.b*S)+1)


def static(T):
    P=[powers(t) for t in T]
    pos=[1,2,7]; pairs=[3,4,5,6]; d=P[7]
    avg=factor([[t[j].x for j in range(1,8)]+[box(-1)] for t in P])[1]
    factor([[P[i][j].y for j in range(2,7)] for i in pairs]
           +[[j*d[j].x for j in range(2,7)]])
    W=[]
    for i in pairs:
        t=T[i]
        u=root((root(norm(t))+t.x)/2)
        W.append([C(u,t.y/(2*u))*P[i][j] for j in range(7)])
    factor([[P[i][j].x for j in range(7)] for i in pos]+[[z.x for z in w] for w in W])
    factor([[z.y for z in w[1:]] for w in W]+[[P[0][j].x for j in range(1,7)],
           [(2*j+1)*d[j].x for j in range(1,7)]])
    for i in range(8):
        w=avg([box(int(i==j)) for j in range(8)])
        check(max(upper(v) for v in w[-2:])<40*S)
    for i,target in ((1,-250),(7,200)):
        rhs=[box(-1)]*8
        rhs[i]+=F(13,1 if i==1 else 2)
        response=avg(rhs)
        print("level response",i,response[-2],response[-1])
        check(response[-2].b<target*S if i==1 else response[-2].a>target*S)
        check(response[-1].a<=0<=response[-1].b)
    return avg


def arrays(T):
    P=[powers(t) for t in T]
    def seq(a):
        return [[t[j] for j in range(1,a+1)] for t in P]
    U,W=seq(6),seq(7)
    U=[[z.x for z in row] for row in U]+[[z.y for z in row] for row in U[3:7]]
    W=[[z.x for z in row] for row in W]+[[-z.y for z in row] for row in W[3:7]]
    L=[-log(norm(t)) for t in T+T[3:7]+[T[-1]]]
    check(sum(upper(v) for v in L)<12*S)
    check(max(upper(z) for row in U+W for z in row)<4*S)
    return U,W,L


def allminors(A,sign):
    values={():box(1)}
    slope={}
    for j in range(len(A[0])):
        new={}
        nexts={}
        for rows in combinations(range(13),j+1):
            if rows[-1]!=12:
                new[rows]=sum((-1)**(i+j)*A[a][j]*values[rows[:i]+rows[i+1:]]
                              for i,a in enumerate(rows))
                continue
            r=A[7][j]*values[rows[:-1]]
            lo,hi=(j+1)*r, sign*r
            for i,a in enumerate(rows[:-1]):
                d,e=slope[rows[:i]+rows[i+1:]]
                t=(-1)**(i+j)*A[a][j]
                lo+=t*d
                hi+=t*e
            nexts[rows]=(lo,hi)
        values,slope=new,nexts
    return {rows:(v,box(0)) for rows,v in values.items()} | slope


def polynomials(T):
    U,W,L=arrays(T)
    u=allminors(U,1)
    w=allminors(W,-1)
    n=80
    check(factorial(13)*8*4**13*16*2*(n+1)**2*6**n*10**14<factorial(n))
    R,J=[box(0)]*(n+1),[box(0)]*(n+1)
    for C,(x,y) in w.items():
        D=tuple(j for j in range(13) if j not in C)
        v,z=u[D]
        s=(-1)**sum(i<j for i in C for j in D)
        a,b=s*x*v,s*(x*z+y*v)
        lam=sum(L[i] for i in C)
        e=box(1)
        for j in range(n+1):
            temp=e*a
            if j:temp+=f*b
            R[j]+=temp
            J[j]+=(-temp if 12 in C else temp)
            f=e
            e=e*lam/(j+1)
    check(all(x.a<=0<=x.b for x in (R[0],R[1],J[0])))
    # Normalize det R by p^2 (1/2-p), subtracting its value at p=1/2.
    Q=[]
    v=box(0)
    for a in reversed(R[3:]):
        v=v/2-a
        Q.append(v)
    y=R[2]-v/2
    print('endpoint residual',y)
    check(y.a<=0<=y.b)
    return Q[::-1],J[1:]


def evaluate(v,t):
    r=box(0)
    for a in reversed(v):r=r*t+a
    e=box(F(1,10**14)).b
    return r+I(-e,e)


def kernels(R,J):
    def ratio(p):
        r,j=evaluate(R,p),evaluate(J,p)
        check(min(r.a,j.a)>0)
        return j/r
    def secant(P):
        out=[]
        a=box(0)
        for v in reversed(P[1:]):
            a=a/2-v
            out.append(a)
        return out[::-1]
    Rq,Jq=secant(R),secant(J)
    r0,j0=evaluate(R,box(F(1,2))),evaluate(J,box(F(1,2)))
    check(60*j0.b<r0.a)
    def bounded(p):
        sec=(evaluate(Jq,p)*r0-evaluate(Rq,p)*j0)/(r0*evaluate(R,p))
        c,s=cosine_sinc(PI*p)
        return upper(2*PI*s*sec-25*c)
    N=1024
    worst,err,err2=0,0,0
    for j in range(N):
        p=I(j*S//(4*N),(j+1)*S//(4*N))
        v=box(F(1,2))-p
        c,s=cosine_sinc(2*PI*p)
        z,w=4*PI*s*ratio(p)/v,4*PI*s*ratio(v)/v
        o=(z-w)/2
        err=max(err,upper(z-29-24*c),upper(w-29+24*c))
        err2=max(err2,bounded(p),bounded(v))
        approx=box(0)
        for k,a in ((1,2435),(3,158),(5,56),(7,32),(9,20)):
            t=k*p
            while 2*t.a>=S:
                t-=box(1)
            approx+=a*cosine_sinc(2*PI*t)[0]/100
        worst=max(worst,upper(o-approx))
    print('Maximum interval bound for odd part error',worst/S)
    print('cosine error',err/S,'secant error',err2/S)
    check(worst*4<3*S and err<5*S and err2<15*S)


def odd_small(m,symbol):
    def sine(j):
        k=j%m
        if 2*k>m:k-=m
        t=2*k*PI/m
        return t*cosine_sinc(t)[1]
    H=[box(F(k,m))*symbol(box(F(k,m))) for k in range(1,m//2+1)]
    K=[2*sum(sine(j*k)/u for k,u in enumerate(H,1))/m for j in range(m)]
    a,b=K[1],K[2]
    check((2*a-b).a>10*S)
    for j in range(3,m):
        check((b-K[j]+K[j-2]).a>10*S)
        check((a-b+K[j-1]-K[j-2]).b<6*S)
    print('PASS inverse kernel for m =',m)


def build_sample(f,T,avg):
    U,W,L=arrays(T)
    data=[]
    for j,t in enumerate(T):
        P=powers(t)
        check(max(norm(v).b for v in P[:8])<16*S)
        _,_,f2,f3,f4=profile(f,P)
        K=P[3]*f3 if j==7 else P[2]*f2
        check(norm(K).a*10**4>S)
        J=6*K+P[4]*f4 if j==7 else C(0)
        check(norm(J).b<S)
        data.append((P,K,J))

    def sample(p,low=False):
        H=[exp(p*l) for l in L]
        A=[u+[v*h for v in w] for u,w,h in zip(U,W,H)]
        up=[t*(j+p) for j,t in enumerate(U[7],1)]
        down=[t*H[-1]*(j-p) for j,t in enumerate(W[7],1)]
        A.append(up+[-v for v in down])
        det,solve=factor(A)
        r=solve([box(-1)]*8+[box(0)]*4+[-p])
        b=sum(x*y for x,y in zip(up+down,r))+p
        if low:
            return -1000*b*det/p
        s=solve([box(0)]*12+[box(1)])
        def jet(P,w,initial,k):
            a,c=C(0),C(0)
            for j in range(7):
                z=initial if j==0 else w[j-1]
                x,y=j+p,j+1-p
                if k==2:x,y=x*x,y*y
                a+=P[j]*(x*z)
                c+=P[j+1]*(y*w[6+j])
            return a,c
        def mixed(A,B):
            return A[0]*B[1]-B[0]*A[1]
        rhs=[]
        for j,(P,K,J) in enumerate(data):
            A1=jet(P,r,box(1),1)
            B1=jet(P,s,box(0),1)
            u=mixed(A1,B1)
            if j==7:
                A2=jet(P,r,box(1),2)
                B2=jet(P,s,box(0),2)
                z=(mixed(A2,B1)+mixed(A1,B2))/K-J*u/(3*K*K)
            else:
                z=u/K
            rhs.append(-z.x)
        m,h=avg(rhs)[-2:]
        theory=-p*(1-p)*s[6]/(13*f[0])
        check((h-theory).a<=0<=(h-theory).b)
        denom=box(F(1,2))-p
        a=10**6*det*det/denom
        return a*(30*h+m),a*(30*h-m),-1000*b*det/denom
    return sample


def grid(f,T,avg):
    sample=build_sample(f,T,avg)
    N=260
    check(2*10**72*2**77*10**14<factorial(77))
    lower=[10**6*S]*4
    upper=[0]*4
    for j in range(N+1):
        k=F(j) if j else F(1,2)
        t=(N**2-k*k)/(N**2+k*k)
        for w in ((1-t)/2,(1+t)/2):
            p=box(w/14)
            values=(*sample(box(F(1,2))-p),sample(p,True))
            for i,v in enumerate(values):
                lower[i]=min(lower[i],v.a)
                upper[i]=max(upper[i],v.b)
    print('sample lower',[v/S for v in lower])
    print('sample upper',[v/S for v in upper])
    e=box(F(1,10**12)).b
    for a,b in zip(lower,upper):
        check(a>2*e and 2*N*N*(a-2*e)>82**2*(a+b+2*e))


if __name__=='__main__':
    f,T=seed()
    avg=static(T)
    R,J=polynomials(T)
    kernels(R,J)
    def symbol(p):
        return (box(F(1,2))-p)*evaluate(R,p)/evaluate(J,p)
    for m in (7,9):
        odd_small(m,symbol)
    for n in range(7,16):
        small(n,symbol)
    grid(f,T,avg)
    print('PASS fourteenfold lift checks')
