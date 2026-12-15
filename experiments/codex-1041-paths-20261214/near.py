"""Nonvanishing trilinear certificates for all eligible input degrees."""
from pathlib import Path
from runpy import run_path

base=run_path(str(Path(__file__).with_name("multipliers.py")))
F, S, C, I, box, power, check, upper, ceildiv, factorial, log, shape, seeds = (
    base[name] for name in ("F", "S", "C", "I", "box", "power", "check", "upper",
                             "ceildiv", "factorial", "log", "shape", "seeds"))

factor=base["factor"]
exponential=base["exponential"]

def verify_all(n,f,T):
    a=(n-1)//2
    b=n//2
    nr=n-1-2*(a-1)
    Z=T[:nr]+[z for t in T[nr:] for z in (t,t.conj())]
    g=f[0]
    check(upper(g)<2*S and ((g.a>S//10+1) or (g.b<-S//10)))
    check(upper(f[1])<4*S)
    norm=lambda z:z.x*z.x+z.y*z.y
    check(sum(upper(log(norm(t))) for t in Z)<12*S)
    L=[log(norm(t)) for t in T]
    U=[];V=[];alpha=[];beta=[]
    for t in T:
        check(900*norm(t).a>S and 16*norm(t).b<25*S)
        F2=power(t,n-2)*(n*(n-1))+sum(power(t,j-2)*(j*(j-1)*f[j-1]) for j in range(2,a+1))
        check(256*norm(F2).a>S)
        alpha.append(C(-1)/(2*F2*power(t,3)))
        beta.append(C(1)/(2*F2*t))
        U.append([power(t,j) for j in range(1,a+1)])
        V.append([power(t,j) for j in range(1,b+1)])
    def mode(p):
        H=[exponential(-p*t) for t in L]
        parts=[u+[v.conj()*h for v in vs] for u,vs,h in zip(U,V,H)]
        M=[[z.x for z in row] for row in parts]+[[z.y for z in row] for row in parts[nr:]]
        d,solve2=factor(M)
        R=solve2([-1]*len(T)+[0]*(a-1))
        LP=[(p+j+1)*R[j] for j in range(a)]
        NP=[(j+1-p)*R[j+a] for j in range(b)]
        ell=[C(p)+sum(z*w for z,w in zip(row,LP)) for row in U]
        nn=[sum(z*w for z,w in zip(row,NP)) for row in V]
        return p,d,ell,nn,H,solve2,R[0],R[a]
    def term(A,B,C):
        p,_,_,_,H,solve2,r1,_=A
        W=[alpha[i]*B[3][i]*C[3][i]+H[i]*(beta[i]*B[2][i]*C[2][i]).conj() for i in range(len(T))]
        t=solve2([w.x for w in W]+[w.y for w in W[nr:]])[a]
        return (1+p)*r1*B[0]*C[0]-2*g*p*(1-p)*t
    def value(z):
        p=box((12+2*z)/35)
        r=1-2*p
        A=mode(p)
        B=mode(r)
        q=((1-p)*(1-p)*(1-r)*A[7]*A[7]*B[7]-4*f[1]/g*p*p*r+
           2*term(A,A,B)+term(B,A,A))
        return -q*A[1]*A[1]*B[1]/(6*g*g)
    ref=7*value(F(0))/8
    print(n,'reference',ref,flush=True)
    check(ref.a>0 or ref.b<0)
    check(min(abs(ref.a),abs(ref.b))*10**6>S)
    grid=200
    worst=0
    for j in range(grid+1):
        z=F(grid**2-j*j,grid**2+j*j)
        for t in ([z,-z] if z else [z]):
            err=upper(value(t)/ref-1)
            check(5*err<S)
            worst=max(worst,err)
    print(n,'PASS near-thirds relative deviation below',ceildiv(worst*10000,S)/10000,flush=True)
if __name__=='__main__':
    check(2*10**160*3**141*10**12<factorial(141))
    for degree in sorted(seeds):
        verify_all(degree,*shape(degree,setup_only=True))
