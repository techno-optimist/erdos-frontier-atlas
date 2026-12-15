"""Independent ordinary-power check of the mixed response at m=7,14.
Only the root enclosures and the dyadic primitives come from the proofs.
Run python3 -IB physical.py from here. No files are written.
"""
from cmath import exp, pi
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

DIR = Path(__file__).resolve().parents[1]


def need(x):
    if not x:
        raise ArithmeticError("failed enclosure")


def mid(x):
    return (x.a + x.b) // 2


def product(x, y):
    return sum(a*b for a,b in zip(x,y))


def solver(A,S,I):
    """An approximate integer inverse followed by a rigorous defect test."""
    n=len(A)
    need(all(len(row)==n for row in A))
    a=[[mid(x) for x in row] for row in A]
    err=[[x.b-mid(x) for x in row] for row in A]
    inv=[row+[S*int(i==j) for j in range(n)] for i,row in enumerate(a)]
    for j in range(n):
        k=max(range(j,n),key=lambda k:abs(inv[k][j]))
        inv[j],inv[k]=inv[k],inv[j]
        pivot=inv[j][j]
        row=[x*S//pivot for x in inv[j]]
        inv[j]=row
        for k in range(n):
            if k!=j:
                t=inv[k][j]
                inv[k]=[x-t*y//S for x,y in zip(inv[k],row)]
    B=[row[n:] for row in inv]
    E=[[abs(x) for x in row] for row in B]
    cols=list(zip(*a))
    widths=list(map(sum,err))
    defects=[sum(abs(product(row,c)-int(i==j)*S*S)
                   for j,c in enumerate(cols))+product(E[i],widths)
             for i,row in enumerate(B)]
    defect=max(defects)
    need(2*defect<S*S)
    print("order",n,"left defect norm <",float(F(defect+1,S*S)))

    def apply(rhs):
        need(len(rhs)==n)
        b=[mid(x) for x in rhs]
        guess=[product(row,b)//S for row in B]
        size=list(map(abs,guess))
        residual=[]
        for row,d,r in zip(a,err,rhs):
            center=product(row,guess)
            residual.append(max(abs(r.a*S-center),abs(r.b*S-center))+product(d,size))
        num=[product(row,residual) for row in E]
        radius=max(num)//(S*S-defect)+1
        radii=[(u+radius*d)//(S*S)+1 for u,d in zip(num,defects)]
        return [I(x-r,x+r) for x,r in zip(guess,radii)]
    return apply


def direct(q,m):
    mod=run_path(str(DIR/{7:"sevenfold.py",14:"fourteen.py",16:"sixteen.py"}[q]))
    C,I,S,box,norm,upper=(mod[k] for k in ("C","I","S","box","norm","upper"))
    if q==7:
        r,s,z,_,d=mod["seed"]()
        T=[r,s,z,z.conj(),d]
    else:
        _,Z=mod["seed"]()
        T=Z[:3]+Z[3:-1]+[t.conj() for t in Z[3:-1]]+[Z[-1]]
    need(len(T)==q-2)
    ell=(m-1)//2
    last=(q*m-1)//2 if q==7 else q*m//2
    real={m} if q==7 else {m,last}
    if q==14 and m%2==0:
        real.add(m//2)
    imag={m//2} if q==16 and m%2==0 else set()
    cols=[(j,b) for j in range(ell+1,last+1)
          for b in ((1,) if j in imag else range(1 if j in real else 2))]
    n=len(cols)+1
    need(n==(q-1)*m)
    print("q",q,"m",m)

    def center(t):
        x,y=mid(t.x),mid(t.y)
        return C(I(x,x),I(y,y))

    def power(o,j):
        if j==0:
            return C(1)
        if j==1:
            return o
        u=power(o,j//2)
        return u*u if j%2==0 else o*u*u

    def orbit(t):
        # Floating-point initial guesses are only used before the residual test.
        seed=complex(mid(t.x)/S,mid(t.y)/S)**(1/m)
        roots=[]
        radius=10**21
        width=1+S//radius
        den=64 if q==16 else 8
        need(den*3**m<radius)
        for j in range(m):
            a=seed*exp(2j*pi*j/m)
            o=center(C(F(a.real),F(a.imag)))
            for _ in range(4):
                o=center((o*(m-1)+t/power(o,m-1))/m)
            r=power(o,m)-t
            need(den*radius*(upper(r.x)+upper(r.y))<S)
            need(den**2*norm(power(o,m-1)*m).a>4*S and norm(o).b<4*S)
            w=I(-width,width)
            z=o+C(w,w)
            need(all(norm(z-v).a>0 for v in roots))
            roots.append(z)
        return roots

    # Root list for Q'_0(z) = i q m z^(m-1) product_T (z^m - T).
    orbits=[orbit(t) for t in T]
    need(orbits[-1][0].x.a>0)
    need(all(v.x.b<orbits[-1][0].x.a for v in orbits[-1][1:]))
    roots=[z for orb in orbits for z in orb]
    need(len(roots)==n-m)
    powers=[]
    for z in roots:
        row=[C(1),z]
        for j in range(2,last+1):
            row.append(row[j//2]*row[j-j//2])
        powers.append(row)

    # Mean value on a splitting pair and value on a simple point have
    # the same differential. Last m rows fix the imaginary first slope.
    A=[[(p[j].x if b==0 else -p[j].y) for j,b in cols]+[box(-1)]
       for p in powers]
    A += [[(p[j].y if b==0 else p[j].x)*j/m for j,b in cols]+[box(0)]
          for p in powers[-m:]]
    solve=solver(A,S,I)

    # Expand Q'_0 about each root to order 3 in ordinary powers.
    def mul(x,y):
        return [sum(x[i]*y[j-i] for i in range(j+1)) for j in range(4)]
    def local(z,j):
        p=[C(1),C(0),C(0),C(0)]
        for _ in range(m-1):
            p=mul(p,[z,C(1),C(0),C(0)])
        zmp=mul(p,[z,C(1),C(0),C(0)])
        f=[v*C(0,m*q) for v in p]
        for k,t in enumerate(T+[T[-1]]):
            k=min(k,len(T)-1)
            constant=C(0) if k==j else T[j]-t
            f=mul(f,[constant]+zmp[1:])
        return f
    qp=[local(z,i//m) for i,z in enumerate(roots)]

    def fit(x,marked):
        rhs=[-(x*p[ell]).x for p in powers]
        rhs+=[box(int(j==marked))-(x*p[ell]).y*ell/m for j,p in enumerate(powers[-m:])]
        v=solve(rhs)
        need(v[-1].a<=0<=v[-1].b)
        if q!=7:
            need(v[-2].a<=0<=v[-2].b)
        coeff=[C(0)]*(last+1)
        coeff[ell]=x
        for w,(j,b) in zip(v,cols):
            coeff[j]+=C(0,w) if b else C(w)
        out=[]
        for i,(p,f) in enumerate(zip(powers,qp)):
            a=sum(j*coeff[j]*p[j-1] for j in range(1,last+1))
            if i==len(powers)-m:
                X0=(a*p[1]).x/m
            if i<len(powers)-m:
                val=a*a/(2*f[1])
            else:
                b=sum(j*(j-1)*coeff[j]*p[j-2] for j in range(2,last+1))
                val=(2*a*b/f[2]-a*a*f[3]/(f[2]*f[2]))/4
            out.append(val.x)
        # Interior quadratics from +Res[A'(z)^2/Q'_0(z)]/(2*local multiplicity)
        # on the RHS. Any second-order slope RHS gives the same h and M.
        second=solve(out+[box(0)]*m)
        return X0,second[-1],second[-2] if q!=7 else box(0)

    def zero(v):
        return v.a<=0<=v.b and upper(v)*10**5<S

    # Marked site 0 gives a real, nonzero Fourier coefficient at every mode.
    X,h,M=fit(C(1),0)
    need(h.a*h.b>0 and X.a*X.b>0)
    if q==14:
        need(X.b<0 and h.a>0 and upper(M)<30*h.a)
    elif q==16:
        need(X.b<0 and h.a>0 and M.b<0 and upper(M)<2000*h.a)
    print("x=1,Y=e0     X0",X,"quadratic h,M",h,M,"ratio",M/h)
    for x,marked in ((C(0),0),(C(0,1),0),(C(1),None)):
        _,v,w=fit(x,marked)
        need(zero(v) and zero(w))
    _,v,w=fit(C(-1),0)
    need(zero(v+h) and zero(w+M))
    if q==14:
        for group,scale in [(1,F(13)),(len(T)-1,F(13,2))]:
            rhs=[box(-1+scale*int(j//m==group)) for j in range(len(roots))]
            w=solve(rhs+[box(0)]*m)
            need(zero(w[-1]))
            need(w[-2].b<-250*S if group==1 else w[-2].a>200*S)
            print("direct response",w[-2])
    if q==16:
        rhs=[box(-1+15*int(j//m==1)) for j in range(len(roots))]
        w=solve(rhs+[box(0)]*m)
        need(zero(w[-1]) and w[-2].a>3500*S)
        print("direct response",w[-2])
    print("PASS")


if __name__=="__main__":
    for q in (7,14,16):
        for m in (7,14):
            direct(q,m)
