"""Exact finite checks for the lower construction. Python 3.9+, no dependencies."""
from fractions import Fraction as F
from math import comb, factorial
import json


def need(ok, why):
    if not ok:
        raise ArithmeticError(why)


def odds(lam,k):
    w=1+lam/(1+lam)
    c=lam/((1+lam)*(1+lam/w))
    u=lam*(1+c)/(1+lam+c)
    for _ in range(k):
        u=w*(1+u)
        u=u/(1+u/lam)
    return u


def terminal(k):
    # Explicit edges for G0. Vertices 0,1,2 are the root, b, c.
    # The extra leaf is 3 and d,z,e are 4,5,6.
    parent=[-1,0,1,2,2,4,5]
    z=5
    for _ in range(k):
        # New root 0, child 1, added P2 on 2,3 and old root 4.
        parent=[-1,0,1,2,1]+[i+4 for i in parent[1:]]
        z+=4
    need(len(parent)==4*k+7 and parent.count(z)==1, "order and port")
    need(all(parent.count(i)<=2 for i in range(len(parent))), "degree")
    return parent,z


def subsets(p):
    def grow(v,S):
        if v==len(p):
            yield S
            return
        yield from grow(v+1,S)
        if p[v]<0 or ((S>>p[v])&1)==0:
            yield from grow(v+1,S+(1<<v))
    yield from grow(0,0)


def masks(k):
    parent,z=terminal(k)
    alpha=2*k+4
    hist=[[[0]*(alpha+1) for _ in range(2)] for _ in range(2)]
    count=0
    for S in subsets(parent):
        m=bin(S).count("1")
        need(m<=alpha, "maximum size")
        hist[S&1][(S>>z)&1][m]+=1
        if m==alpha:
            need((S>>z)&1==0, "attachment vertex in maximum")
            need((S>>(z+1))&1, "moving attachment to e did not fail")
        count+=1
    need(all(x[0][-1]>0 for x in hist), "both conditional maxima")
    for lam in map(F,(1,7,100,10000)):
        Z=[]
        for row in hist:
            vacant,present=[sum(n*lam**i for i,n in enumerate(c)) for c in row]
            Z.append(vacant+present)
            need(lam*present<=3*Z[-1], "attachment probability")
        need(Z[1]/Z[0]==odds(lam,k), "root odds")
    return count


def bracketing():
    for k in range(4,33):
        m=3*2**k-2
        for side in (-1,1):
            lam=F(m**3)*(2 if side==1 else F(1,2))
            r=odds(lam,k)
            need(side*(r*(1+r)**2-lam)<0, "root bracket")


def broadcast():
    # Check counts through generation four without using a Gaussian proxy.
    cases=0
    for p in (F(5,6),F(19,20),F(99,100)):
        q=p/(1+p)
        a=2*p
        B=2*p*p
        need(p*(1-q)==q, "stationarity")
        for initial in (0,1):
            law={initial:F(1)}
            for ell in range(4):
                following={}
                for j,prob in law.items():
                    trials=2*(2**ell-j)
                    here=(j-q*2**ell)/(-a)**ell
                    mean=var=0
                    for i in range(trials+1):
                        w=comb(trials,i)*p**i*(1-p)**(trials-i)
                        following[i]=following.get(i,0)+prob*w
                        value=(i-q*2**(ell+1))/(-a)**(ell+1)
                        mean+=value*w
                        var+=(value-here)**2*w
                    need(mean==here and var<=(1-p)/B**(ell+1), "martingale")
                    cases+=1
                need(sum(following.values())==1, "total mass")
                law=following
    return cases


def shape(h):
    # Count the components independently by the binary-tree recurrence.
    k=(h-1).bit_length()
    size,alpha,gain=4*k+7,2*k+4,0
    total=multiplicity=0
    for j in range(h+1):
        factor=int(j==h)+17*int(5<=h-j<=h//2)
        total+=factor*(3*size+1)
        multiplicity+=factor
        exact=2**j*(2*k+4)+sum(2**(j-i) for i in range(1,j+1,2))
        need(alpha==exact and gain==j%2, "alternating gain")
        size,alpha,gain=2*size+1,2*alpha+1-gain,1-gain
    copies=1+17*(h//2-4)
    need(multiplicity==copies, "tree count")
    power=2**h+17*(2**(h-4)-2**(h-h//2))
    need(total==(12*k+24)*power-2*copies, "total order")
    return total+copies


def tower():
    vals={F(0)}
    u=F(3,32)
    for j in range(1,14):
        step=F(3,2)*F(1,2**(j+4))
        vals={x+v for x in vals for v in (-step,step)}
        size=2**j
        need(vals=={u*F(2*i+1-size,size) for i in range(size)}, "binary digits")
    need(16*u==F(3,2) and F(17,5)>3, "shift and Fourier exponent")
    return len(vals)


def convolution(P,Q):
    V=[0]*(len(P)+len(Q)-1)
    for i,x in enumerate(P):
        for j,y in enumerate(Q):
            V[i+j]+=x*y
    return V


def derivative(P):
    return [i*x for i,x in enumerate(P) if i]


def spline():
    # Recompute the density polynomial near 0 in units of u via full
    # inclusion-exclusion on the cube, omitting the common positive factor.
    P=[0]*17
    for shift in (-16,16):
        for j in range(18):
            offset=17+shift-2*j
            if offset>0:
                for i in range(17):
                    P[i]+=(-1)**j*comb(17,j)*comb(16,i)*offset**(16-i)
    need(P==[comb(16,i)*(1+(-1)**i) for i in range(17)], "spline")
    V=derivative(P)
    det=[x-y for x,y in zip(convolution(P,derivative(V)),convolution(V,V))]
    lower=det[0]-sum(F(abs(c),64**i) for i,c in enumerate(det) if i)
    need(lower>0, "log-curvature")
    # Dropping one uniform makes the two translated supports touch only at 0.
    damaged=sum((-1)**j*comb(16,j)*max(0,16+shift-2*j)**15
                for j in range(17) for shift in (-16,16))
    need(damaged==0 and P[0]>0, "support control")
    return lower.numerator//lower.denominator


def main():
    counted=[masks(k) for k in range(4)]
    bracketing()
    tests=broadcast()
    orders=[shape(h) for h in range(10,129)]
    need(all(x<y for x,y in zip(orders,orders[1:])), "size thresholds")
    for n in range(1,100):
        alpha=(n+1)//2
        for d in range(alpha+1):
            j=alpha-d
            need(comb(n+1-j,j)*factorial(2*d)<=(n+1)**(2*d+1), "path bound")
    need(2*F(3,32)/64*F(1,3)*F(2,99)==F(1,50688), "constant")
    print(json.dumps({"terminal_masks":counted, "brackets":29,
                      "martingale_rows":tests, "order_thresholds":len(orders),
                      "uniform_grid":tower(), "scaled_determinant_lower":spline()}))


if __name__=="__main__":
    main()
