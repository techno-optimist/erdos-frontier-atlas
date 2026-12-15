"""Small exact tests of the diagonal splitting, recovery identities and the tilt."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb, gcd


def require(condition, what):
    if not condition:
        raise ArithmeticError(what)


@lru_cache(None)
def minima(m, I, K, p, x, y):
    """Greedy independent Taylor rows over Q, using primitive integer rows."""
    cols = list(product(range(m+1), range(I+1), range(K+1)))
    rows = sorted((p*a+x*s+y*r,a,s,r) for s in range(I+1) for r in range(K+1)
                  for a in range(3*m+I+K-s-r+1))
    piv, weights = {}, []
    for w,a,s,r in rows:
        b = [comb(j,s)*comb(l,r)*comb(3*h+j+l-s-r,a)
             if j>=s and l>=r else 0 for h,j,l in cols]
        for i in range(len(cols)):
            if not b[i]:
                continue
            if i not in piv:
                piv[i]=b
                weights.append(w)
                break
            g = piv[i]
            b[i:] = [v*g[i]-u*b[i] for v,u in zip(b[i:],g[i:])]
            t = gcd(*b[i:])
            if t>1:
                b[i:] = [v//t for v in b[i:]]
        if len(piv)==len(cols):
            return tuple(weights)
    raise ArithmeticError("missing rank")


def blocks(m,I,K,p,x):
    return tuple(sorted(w+x*j for j in range(min(I,K)+1)
                        for w in minima(m,I+K-2*j,0,p,x,x)))


def polar(a,b,j,Y,W):
    return sum(Q(comb(a,l)*comb(b,j-l),comb(a+b,j))*Y**l*W**(j-l)
               for l in range(j+1))


def check_polar():
    sizes = list(product(range(4),range(4),range(4)))
    n=0
    for I,K in product(range(6),repeat=2):
        for j in range(I+K+1):
            for t,d,E,F in [(Q(11,7),Q(5,9),Q(2,9),Q(-4,3)),
                             (Q(-1),Q(2),Q(0),Q(1,2))]:
                lhs=polar(I,K,j,t+d*E,t+d*F)
                rhs=sum(comb(j,r)*t**(j-r)*d**r*polar(I,K,r,E,F)
                        for r in range(j+1))
                require(lhs==rhs,"affine substitution")
                n+=1
    print("Polarization identities",n)
    j=0
    for p,x in [(2,15),(3,23),(5,5),(4,9)]:
        for m,I,K in sizes:
            require(minima(m,I,K,p,x,x)==blocks(m,I,K,p,x),"filtration")
            j+=1
    print("Full rational pivot cost lists versus disjoint blocks",j)
    require(minima(2,2,2,3,23,19)!=blocks(2,2,2,3,23),"missed unequal costs")
    require(minima(2,2,2,3,23,23)!=minima(2,4,0,3,23,23),"missed collapse")
    print("Rejected unequal angular costs and diagonal-only truncation")


def check_inverse():
    n=0
    # Synthetic points satisfy the two product identities only.
    for H in (16,24,64):
        for v in range(1,47,2):
            for B in range(1,H*v):
                if (H*v-1)%B:
                    continue
                A=(H*v-1)//B
                for a in (1,2,3,7):
                    s=Q(a*A*v*v-1,B*B)
                    if not s:
                        continue
                    q,z=s/a,Q(v,B)
                    require(Q(1,H*z-A)==B and z/(H*z-A)==v,"B,v")
                    require((H*z-A)**2/(A*z*z-q)==a,"a")
                    n+=1
    print("Rational inverse checks",n)
    # Reverse the subtraction in the denominator.
    A,v,H,a=5,1,16,2
    z,q=Q(1,3),Q(1,2)
    require((H*z-A)**2/(q-A*z*z)!=a,"wrong sign")
    require(A*v*v*a==1+9,"synthetic row")
    # On the reducible relation (s-4a)(s-4a-1) the first fiber f=0
    # contains the whole line. Move the slope by one and recover a.
    def fiber(f,r):
        return (f*(f-1), (2*f-1)*(r-4), (r-4)**2)
    require(not any(fiber(0,4)) and fiber(0,3)[-1]!=0,"bad tilt")
    for a in range(1,33):
        for residue in (0,1):
            u,w,z=fiber(a+residue,3)
            require(z*a*a+w*a+u==0,"linear fiber")
    # R(a,s)=(s-4a)^2-a. A nondegenerate conic.
    for t in range(1,60):
        a=t*t
        s=4*a+t
        f=s-3*a
        require(a*a-(2*f+1)*a+f*f==0,"tilted fiber")
    print("Rejected inverse with wrong sign and first exceptional tilt")


if __name__=="__main__":
    check_polar()
    check_inverse()
