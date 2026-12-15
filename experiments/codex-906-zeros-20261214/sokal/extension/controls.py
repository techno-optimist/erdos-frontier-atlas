"""Independent algebra checks for saddle.md and the second-root signs."""
from fractions import Fraction as F
from collections import defaultdict
from math import factorial as fac, comb
from pathlib import Path
import runpy


BASE = Path(__file__).resolve().parent.parent


def need(test):
    if not test:
        raise ValueError("independent algebraic control failed")


def choose(d,k):
    if d<0:
        return (-1)**k * comb(k-d-1,k)
    return comb(d,k)


def lagrange(which, N):
    """Solve Z=1+u or W=2+u by Lagrange inversion in a dummy variable."""
    terms=[]
    for k in range(2,N+3):
        b=k*(k-1)//2
        if b>N:
            break
        if which==1:
            terms.append((b,k,F((-1)**k,fac(k))))
        else:
            terms.append((b,k,F(2*(-1)**k,fac(k+1))))
    if which==2:
        terms.append((1,-1,F(-2)))
    v=[F(1)]+[F(0)]*N
    powers={(0,0):F(1)}
    for j in range(1,N+1):
        new=defaultdict(F)
        for (m,e),d in powers.items():
            for b,k,c in terms:
                if m+b<=N:
                    new[m+b,e+k]+=c*d
        powers=new
        for (m,e),d in powers.items():
            if which==1:
                v[m]+=d*choose(e,j-1)/j
            else:
                v[m]-=d*2*choose(e-2,j-1)*F(2)**(e-j-1)/j
    return v


def mul(a,b):
    return [sum((x*b[m-i] for i,x in enumerate(a[:m+1]) if x),F(0)) for m in range(len(b))]


def graph(nmax,M):
    """Count connected graphs by removing the component containing label 1."""
    C=[None]
    for n in range(1,nmax+1):
        p=[F(0)]*(M+1)
        if comb(n,2)<=M:
            p[comb(n,2)]=F(1)
        for j in range(1,n):
            d=comb(n-j,2)
            for i in range(M-d+1):
                p[i+d]-=comb(n-1,j-1)*C[j][i]
        C.append(p)
        if n>1:
            D=[c*F((-1)**(n-1),fac(n-1)) for c in p]
            need(D[0]==1)
            D[0]=F(0)
            row=D
            a=[F(-1)]+[F(0)]*M
            ell=[F(0)]*(M+1)
            coef=F(1)
            for k in range(1,M+1):
                coef=coef*(F(1,n)-k+1)/k
                for i in range(k,M+1):
                    a[i]-=row[i]*coef
                    ell[i]+=row[i]*F(i*(-1)**(k+1),n*k)
                row=mul(D,row)
            yield n,a,ell


def main():
    N=40
    z=lagrange(1,N)
    e=lagrange(2,N)
    f=[v/2 for v in mul(z,e)]
    need(min(f)>0 and max(e[1:])<0)
    need(f[:3]==[F(1,2),F(1,6),F(5,72)] and e[:3]==[1,F(-1,6),F(-5,18)])
    first=[F(1)]
    for j in range(1,N+1):
        first.append(-sum(first[i]*z[j-i] for i in range(j)))
    need(9*e[2]==10*first[2] and all(9*e[j]<10*first[j]<0 for j in range(3,N+1)))
    print("Sharp mixed comparison through", N)
    print("Lagrange series through", N+1, "ratio and",N,"reciprocal")
    mod=runpy.run_path(str(BASE/"cumulants.py"))
    M=32
    scale,tables=mod['tables'](M)
    prod=[[scale[i]//(scale[j]*scale[i-j]) for j in range(i+1)] for i in range(M+1)]
    for n,a,ell in graph(13,M):
        b,v=mod['extract'](n,tables[n-1],scale,prod)
        need(a[1:]==b[1:] and ell==v)
    need(mul(z[:M+1],[-x for x in mod["extract"](M+1,tables[M],scale,prod)[0]])==[1]+M*[0])
    print("Direct graph recurrence and generalized binomial series through order 13, degree 32")
    print("Limit agrees with inverse of Lagrange series to degree 32")
    # Absolute bounds on accumulated scaled floors, order J, for the 64-term moments.
    err=F(2)
    for j in range(1,31):
        err=max(err,2+32*err/j)
    need(err<2**63)
    # k^8 <= (k+1)...(k+8), using exact Stirling decomposition instead of that bound.
    a=[1]
    for i in range(8):
        a=[0]+[(a[s-1]+(s*a[s] if s<len(a) else 0)) for s in range(1,len(a)+1)]
    need(sum(x*8**j for j,x in enumerate(a))*3000<2**60)
    print("Absolute recurrence and moment majorants pass")


if __name__=="__main__":
    main()
