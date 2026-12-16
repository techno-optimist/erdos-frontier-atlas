"""Exact binary moment test. Polynomials have integer coefficients, low first."""
from math import comb
from functools import lru_cache
import json


def need(ok,why):
    if not ok:
        raise ArithmeticError(why)


def add(*polys):
    v=[0]*max(map(len,polys))
    for a in polys:
        for j,c in enumerate(a):
            v[j]+=c
    return tuple(v)


def scale(a,k):
    return tuple(x*k for x in a)


def mul(*polys):
    a=(1,)
    for b in polys:
        c=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    if y:
                        c[i+j]+=x*y
        a=tuple(c)
    return a


p=(0,1)
one=(1,)
pp=(1,1)
n=12
z=[(0,)*k+((-2)**k,) for k in range(n+1)]
det=[mul(add(x,(-2,)),add(x,(0,2))) for x in z]


@lru_cache(None)
def adjust(j,sizes,skip=False):
    """R_j divided by the R_i for i in sizes, omitting det[j] if skip."""
    result=one
    for k in range(2,j+1):
        e=j//k-sum(i//k for i in sizes)-int(skip and k==j)
        need(e>=0,"divisibility")
        for _ in range(e):
            result=mul(result,det[k])
    return result


def entry(X,Y,j,interior=False):
    return add(*(scale(mul(X[i],Y[j-i],adjust(j,(i,j-i),interior)),
                       comb(j,i)) for i in range(int(interior),j+1-int(interior))))


def triple(X):
    square=[entry(X,X,j) for j in range(n+1)]
    return [entry(X,square,j) for j in range(n+1)]


def numerators():
    X=[one,(0,-1)]
    Y=[one,one]
    V=[one,(0,0,1)]
    for j in range(2,n+1):
        b=entry(V,V,j,True)
        c=entry(X,X,j,True)
        X.append(add(mul(z[j],b),mul((0,2),c)))
        Y.append(add(scale(b,2),mul(add(z[j],(-2,2)),c)))
        V.append(add(mul((1,-1),X[j]),mul(p,Y[j])))
    return [add(mul(p,x),v) for x,v in zip(triple(X),triple(V))]


def positive(a):
    """Clear denominators at p=(1629+2000x)/(2000+2000x)."""
    result=(a[-1],)
    factor=one
    for c in reversed(a[:-1]):
        factor=mul(factor,(2000,2000))
        result=add(mul(result,(1629,2000)),scale(factor,c))
    need(min(result)>0,"positive coefficients")
    return len(result)


def transfer_constants():
    from fractions import Fraction as F
    from math import factorial
    def exp_bounds(x):
        s=sum(x**j/factorial(j) for j in range(13))
        return s,s+x**13/factorial(13)/(1-x/14)
    need(exp_bounds(F(".69"))[1]<2<exp_bounds(F(".694"))[0],"log two")
    need(exp_bounds(F(".41"))[0]>F(3,2),"log three halves")
    need(3<exp_bounds(F("1.1"))[0] and
         exp_bounds(F("1.1"))[1]*F(".32")<1,"tail dichotomy")
    need(exp_bounds(F(".82"))[1]*F(".43")<1 and
         exp_bounds(F(".6"))[1]*F(".54")<1 and
         exp_bounds(F(".6"))[0]>F(129,71),"middle exponentials")
    need(F("1.42")**2>2 and F("2.5")*F(".69")/F("3.42")>F(".5")
         and F("2.5")*F(".694")/3<F(".58"),"slope range")
    u=F(".29")
    need((1-u*u)*(2-24/(5-u)**2)<F(".85"),"curvature cut")
    a,k=F(".58"),F(".42")
    g=F(".69")-a*k*F("1.02")/2
    need(g>F(".565") and g>F(4,3)*a*a,"left convexity")
    for e,B in [(F(".54"),F("1.04")),(F(".43"),F(".85"))]:
        need(g*e>a*a*(B-F(".96")*F("1.04")/4),"right convexity")
    need(F(".25")**2<4*F(".1")*F("1.65"),"tail derivative")
    need(F(8,5)*(1+F(".14")*F(".32"))>F(208,125),"outer pair")


def test_moments():
    """Independently evaluate selected moments with rational probabilities."""
    from fractions import Fraction as F
    def value(A,t):
        u=0
        for c in reversed(A):
            u=t*u+c
        return u
    def conv(X,Y,j):
        return sum(comb(j,i)*X[i]*Y[j-i] for i in range(j+1))
    numer=numerators()
    for t in (F(1629,2000),F(9,10),F(1)):
        q=t/(1+t)
        X=[F(1),-q]
        Y=[F(1),1-q]
        V=[F(1),t-q]
        for j in range(2,n+1):
            # Zero the unknown last moment before forming the other terms.
            X.append(F(0))
            V.append(F(0))
            a=(-2*t)**j
            x=conv(X,X,j)
            v=conv(V,V,j)
            X[j]=(v+2*t*x/a)/(a-2*(1-t)-4*t/a)
            Y.append((x+2*X[j])/a)
            V[j]=(1-t)*X[j]+t*Y[j]
        def cube(A):
            B=[conv(A,A,j) for j in range(n+1)]
            return [conv(A,B,j) for j in range(n+1)]
        for j,(x,v) in enumerate(zip(cube(X),cube(V))):
            R=1
            for k in range(2,j+1):
                a=(-2*t)**k
                R*=((a-2)*(a+2*t))**(j//k)
            need(value(numer[j],t)==(q*x+(1-q)*v)*R*(1+t)**(j+1),
                 "moment denominator")


def verify():
    transfer_constants()
    test_moments()
    need(2*1629**2>2000**2,"binary variance denominator")
    moments=numerators()
    need(all(v==0 for v in moments[1]),"zero mean")
    # N_2/(R_2*(1+p)^3) < 3.
    variance=add(scale(mul(pp,pp,pp,det[2]),3),scale(moments[2],-1))
    counts=[positive(variance)]
    # Rewrite all moments over R_12*(1+p)^13.
    M=[mul(v,adjust(n,(j,)),*([pp]*(n-j))) for j,v in enumerate(moments)]
    base=(20000,0,-7000,0,740,0,-23)
    P=mul(base,base)
    f=add(*(scale(M[j],(j+1)*c) for j,c in enumerate(P)))
    g=add(*(scale(M[j-1],j*c) for j,c in enumerate(P) if j))
    for sign in (-3,3):
        counts.append(positive(add(scale(f,-1),scale(g,sign))))
    return counts


if __name__=="__main__":
    print(json.dumps({"strict_coefficient_counts":verify()}))
