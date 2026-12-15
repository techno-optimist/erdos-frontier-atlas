"""Exact interval checks for a sixteenfold lift."""
from fractions import Fraction as F
from math import factorial, isqrt
from itertools import combinations
from pathlib import Path
from runpy import run_path

core=run_path(str(Path(__file__).with_name("fourteen.py")))
S,I,C,box,upper,norm,check,factor,log,PI,cosine_sinc,exp,root,evaluate=(
    core[name] for name in ("S","I","C","box","upper","norm","check","factor",
                            "log","PI","cosine_sinc","exp","root","evaluate")
)

CENTER=[-1480266416820,-156018355780546,126380155681762,58502999875438,
        58077404160479,107801149712805,-71867782677979,-471692952249,
        87653329156204,74718935213048,70788395984870,17254084493854,
        102055738417271,-12365582786580,70161178185581,-55693231909878,
        88935752263660,-98235454656627,37352732403560,66664322883195]


def unpack(x):
    return (x[:6]+[box(F(-284,100))],
            [C(t) for t in x[6:9]]+[C(*x[j:j+2]) for j in range(9,19,2)]+[C(x[-1])])


def powers(t):
    p=[C(1)]
    for _ in range(16):
        p.append(p[-1]*t)
    return p


def profile(f,p):
    def value(k):
        return sum(x*p[j-k]*(factorial(j)//factorial(j-k))
                   for j,x in list(enumerate(f,1))+[(16,1)] if j>=k)
    return [value(k) for k in range(5)]


def equations(x):
    f,T=unpack(x)
    y,J=[],[]
    for j,t in enumerate(T):
        index=j+6 if j<3 else 9+(j-3)*2
        pair=3<=j<8
        p=powers(t)
        a,b,c,d,_=profile(f,p)
        def add(v,df,dt,imag=False):
            row=df+[C(0)]*14
            row[index]=dt
            if pair:row[index+1]=C(0,1)*dt
            J.append([(z.y if imag else z.x) for z in row])
            y.append(v.y if imag else v.x)
        db=[i*p[i-1] for i in range(1,7)]
        add(b,db,c)
        if pair:
            add(b,db,c,True)
            add(a,p[1:7],b,True)
        if j==8:
            add(c,[C(0)]+[i*(i-1)*p[i-2] for i in range(2,7)],d)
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
    check(f[0].b<0 and T[0].x.b<T[1].x.a<T[1].x.b<0<T[-1].x.a<T[-1].x.b<T[2].x.a)
    check(all(t.y.a>0 for t in T[3:8]))
    check(all(norm(t-v).a>0 for j,t in enumerate(T) for v in T[:j]))
    check(profile(f,powers(T[-1]))[3].x.b<0)
    return f,T


def static(T):
    P=[powers(t) for t in T]
    pairs=range(3,8)
    d=P[8]
    avg=factor([[t[j].x for j in range(1,9)]+[box(-1)] for t in P])[1]
    factor([[P[i][j].y for j in range(2,8)] for i in pairs]
           +[[j*d[j].x for j in range(2,8)]])
    W=[]
    for i in pairs:
        t=T[i]
        u=root((root(norm(t))+t.x)/2)
        W.append([C(u,t.y/(2*u))*P[i][j] for j in range(8)])
    factor([[P[i][j].x for j in range(1,8)] for i in (2,8)]
           +[[z.x for z in w[1:]] for w in W])
    factor([[z.y for z in w] for w in W]
           +[[P[i][j].x for j in range(8)] for i in (0,1)]
           +[[(2*j+1)*d[j].x for j in range(8)]])
    for i in range(9):
        w=avg([box(int(i==j)) for j in range(9)])
        check(max(upper(v) for v in w[-2:])<300*S)
    rhs=[box(-1)]*9
    rhs[1]+=15
    r=avg(rhs)
    print('response',r[-2],r[-1])
    check(r[-2].a>3500*S and r[-1].a<=0<=r[-1].b)
    return avg


def arrays(T):
    P=[powers(t) for t in T]
    def seq(a):
        return [[t[j] for j in range(1,a+1)] for t in P]
    U,W=seq(7),seq(8)
    U=[[z.x for z in row] for row in U]+[[z.y for z in row] for row in U[3:8]]
    W=[[z.x for z in row] for row in W]+[[-z.y for z in row] for row in W[3:8]]
    L=[-log(norm(t)) for t in T+T[3:8]+[T[-1]]]
    check(sum(upper(v) for v in L)<16*S)
    check(max(upper(z) for row in U+W for z in row)<4*S)
    return U,W,L


def allminors(A,sign):
    values={():box(1)}
    slope={}
    for j in range(len(A[0])):
        new={}
        nexts={}
        for rows in combinations(range(15),j+1):
            if rows[-1]!=14:
                new[rows]=sum((-1)**(i+j)*A[a][j]*values[rows[:i]+rows[i+1:]]
                              for i,a in enumerate(rows))
                continue
            r=A[8][j]*values[rows[:-1]]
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
    n=96
    check(factorial(15)*9*4**15*4*2*8**n*10**14<factorial(n))
    R,J=[box(0)]*(n+1),[box(0)]*(n+1)
    for C,(x,y) in w.items():
        D=tuple(j for j in range(15) if j not in C)
        v,z=u[D]
        s=(-1)**sum(i<j for i in C for j in D)
        a,b=s*x*v,s*(x*z+y*v)
        lam=sum(L[i] for i in C)
        e=box(1)
        for j in range(n+1):
            temp=e*a
            if j:temp+=f*b
            R[j]+=temp
            J[j]+=(-temp if 14 in C else temp)
            f=e
            e=e*lam/(j+1)
    check(all(x.a<=0<=x.b for x in (R[0],R[1],J[0])))
    return R[2:],J[1:]


def kernels(R,J):
    def ratio(p):
        r,j=evaluate(R,p),evaluate(J,p)
        check(r.b<0<j.a)
        return -j/r
    N=1024
    worst=0
    for j in range(N):
        p=I(j*S//(4*N),(j+1)*S//(4*N))
        v=box(F(1,2))-p
        c,s=cosine_sinc(2*PI*p)
        z,w=4*PI*s*ratio(p),4*PI*cosine_sinc(2*PI*v)[1]*ratio(v)
        c2=cosine_sinc(4*PI*p)[0]
        c3=cosine_sinc(2*PI*(3*p if j<683 else 3*p-1))[0]
        c4=cosine_sinc(2*PI*(4*p if j<512 else 4*p-1))[0]
        e=(121-20*c2-2*c4)/100
        o=(91*c+5*c3)/100
        worst=max(worst,upper(z-e-o),upper(w-e+o))
    print('cosine error',worst/S)
    check(1000*worst<34*S)


def build_sample(f,T,avg):
    U,W,L=arrays(T)
    data=[]
    for j,t in enumerate(T):
        P=powers(t)
        check(max(norm(v).b for v in P[:9])<16*S)
        _,_,f2,f3,f4=profile(f,P)
        K=P[3]*f3 if j==8 else P[2]*f2
        check(norm(K).a*10**12>S)
        J=6*K+P[4]*f4 if j==8 else C(0)
        check(norm(J).b<10**8*S)
        data.append((P,K,J))

    def sample(p,low=False):
        H=[exp(p*l/2) for l in L]
        H=[t*t for t in H]
        A=[u+[v*h for v in w] for u,w,h in zip(U,W,H)]
        up=[t*(j+p) for j,t in enumerate(U[8],1)]
        down=[t*H[-1]*(j-p) for j,t in enumerate(W[8],1)]
        A.append(up+[-v for v in down])
        det,solve=factor(A)
        r=solve([box(-1)]*9+[box(0)]*5+[-p])
        b=sum(x*y for x,y in zip(up+down,r))+p
        if low:
            return b*det/p
        s=solve([box(0)]*14+[box(1)])
        def jet(P,w,initial,k):
            a,c=C(0),C(0)
            for j in range(8):
                z=initial if j==0 else w[j-1]
                x,y=j+p,j+1-p
                if k==2:x,y=x*x,y*y
                a+=P[j]*(x*z)
                c+=P[j+1]*(y*w[7+j])
            return a,c
        def mixed(A,B):
            return A[0]*B[1]-B[0]*A[1]
        rhs=[]
        for j,(P,K,J) in enumerate(data):
            A1=jet(P,r,box(1),1)
            B1=jet(P,s,box(0),1)
            u=mixed(A1,B1)
            if j==8:
                A2=jet(P,r,box(1),2)
                B2=jet(P,s,box(0),2)
                z=(mixed(A2,B1)+mixed(A1,B2))/K-J*u/(3*K*K)
            else:
                z=u/K
            rhs.append(-z.x)
        m,h=avg(rhs)[-2:]
        theory=-p*(1-p)*s[7]/(15*f[0])
        check((h-theory).a<=0<=(h-theory).b)
        a=det*det
        return -a*m,a*(2000*h+m),-b*det
    return sample


def grid(f,T,avg):
    sample=build_sample(f,T,avg)
    N=144
    check(2*10**90*3**101*10**14<factorial(101))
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
        check(a>2*e and 2*N*N*(a-2*e)>106**2*(a+b+2*e))



def check_odd(R,J):
    def H(p):
        return -p*evaluate(R,p)/evaluate(J,p)
    kappa=1/root(box(3))
    for m,triple,interval in ((7,(0,5,2),(0,1)),(9,(0,6,2),(F(-1,2),F(1,2))),
                              (11,(-1,1,0),(0,1)),(13,(-1,1,0),(F(-1,2),F(1,2))),
                              (15,(-1,1,0),(-1,1))):
        def trig(j):
            i=j%(2*m)
            if i>m:i-=2*m
            t=PI*i/m
            c,s=cosine_sinc(t)
            return c,s*t
        h=[H(box(F(k,m))) for k in range(1,(m+1)//2)]
        K=[2*sum(trig(4*j*k)[1]/z for k,z in enumerate(h,1))/m for j in range(m)]
        x,y,z=[j%m for j in triple]
        A,B=K[y-x],K[z-x]
        D=A-B+K[z-y]
        for q in interval:
            v=[trig(q-2*j)[0] for j in range(m)]
            a=(v[z]-v[y])/(D+kappa)
            b=(v[x]-v[z])/(D-kappa)
            def positive(u,zero):
                check(u.a<=0<=u.b if zero else u.a>0)
            positive(a,(m==7 and q==0) or (m in (11,15) and q==1))
            positive(b,m==15 and q==-1)
            for j in range(m):
                if j in (x,y,z):continue
                Y=v[j]-v[x]+(kappa-B+K[j-x]-K[j-z])*a+(A-B+K[j-y]-K[j-z])*b
                positive(-Y,(m in (11,15) and q==1 and j==2)
                            or (m==15 and q==-1 and j==m-2))
        print('PASS three-site test for m =',m)


if __name__=='__main__':
    f,T=seed()
    avg=static(T)
    grid(f,T,avg)
    R,J=polynomials(T)
    kernels(R,J)
    check_odd(R,J)
    print('PASS sixteenfold lift checks')
