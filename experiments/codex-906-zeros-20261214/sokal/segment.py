"""A dyadic contour certificate on q=(t-i)/(t+i), 0 <= t <= 32.

All decisions use integers. A rational multiplier P and a linear polynomial
are generated afresh for each closed interval. No root solver is required.
"""
from fractions import Fraction as F
from math import comb, factorial, isqrt

S = 1 << 120
K = 56
J = 3
N = 196
B = [k*(k-1)//2 for k in range(K+1)]
KNOTS = [(0,96),(1,96),(2,112),(4,156),(8,244),(12,329),(16,407),(20,484),(24,560),(28,640),(32,716)]


def need(ok, why):
    if not ok:
        raise ArithmeticError(why)


def radius(t):
    for (x,g),(y,h) in zip(KNOTS,KNOTS[1:]):
        if x <= t <= y:
            return (g+(h-g)*(t-x)/F(y-x))/100
    raise ValueError('outside the piecewise linear range')


def mul(u,v):
    x,y = u
    a,b = v
    return x*a-y*b, x*b+y*a


def power(z, k):
    ans = 1,0
    while k:
        if k & 1:
            ans = mul(ans,z)
        k //= 2
        if k:
            z = mul(z,z)
    return ans


def norm(z):
    return abs(z[0])+abs(z[1])


def coefficients(t, R):
    """Componentwise floors at scale S, directly from exact rational powers."""
    a,b = t.as_integer_ratio()
    z = (a*a-b*b,-2*a*b)
    den = a*a+b*b
    p,r = R.as_integer_ratio()
    coeff = []
    for k,l in enumerate(B):
        x,y = power(z,l)
        d = factorial(k)*r**k*den**l
        h = S*p**k
        coeff.append((x*h//d,y*h//d))
    return coeff


def suggest(A):
    """Find a near reciprocal after removing one zero. Only a proposal."""
    inv = [(S,0)]
    for k in range(1,N+1):
        u = v = 0
        for i in range(1,min(k,K)+1):
            x,y = mul(A[i],inv[k-i])
            u -= x
            v -= y
        inv.append((u//S,v//S))
    a,b = inv[-2]
    if a*a+b*b == 0:
        return None
    c,d = mul(inv[-1],(a,-b))
    lam = (c*S//(a*a+b*b),d*S//(a*a+b*b))
    P = [inv[0]]
    for i in range(1,N):
        u,v = mul(inv[i-1],lam)
        P.append((inv[i][0]-u//S,inv[i][1]-v//S))
    return P,lam


def convolution_error(A,P,lam,j):
    """L1 norm times S squared. At j=0 subtract 1-lam*z."""
    xx = [0]*(len(A)+len(P)-1)
    yy = xx.copy()
    for i,(x,y) in enumerate(A):
        factor = comb(B[i],j)
        if not factor:
            continue
        x *= factor
        y *= factor
        for k,(a,b) in enumerate(P,i):
            xx[k] += x*a-y*b
            yy[k] += x*b+y*a
    if j == 0:
        xx[0] -= S*S
        xx[1] += S*lam[0]
        yy[1] += S*lam[1]
    return sum(map(abs,xx))+sum(map(abs,yy))


def test(a,b, damage=None):
    t = (a+b)/2
    d = (b-a)/(1+a*a)
    R = radius(b)
    r = radius(a)/R
    need(0 < r <= 1 and R < K+2, 'invalid radii')
    A = coefficients(t,R)
    proposal = suggest(A)
    if not proposal:
        return 'proposal'
    P,lam = proposal
    if damage == 'multiplier':
        P[0] = (0,0)
    if damage == 'direction':
        lam = -lam[0],-lam[1]
    if damage == 'scale':
        lam = 0,0
    low = F(isqrt(lam[0]**2+lam[1]**2),S)
    slack = min(F(1,4),low*r-1)
    if slack <= 0:
        return 'slack'
    # The only zero must be near R/lam. Check that its negative has large real part.
    real = -R*S*lam[0]/(lam[0]**2+lam[1]**2)
    slack = min(slack,(real-F(2,3))*low/R)
    if slack <= 0:
        return 'slack'
    pn = F(sum(map(norm,P)),S)
    tail = R**(K+1)/factorial(K+1)/(1-R/(K+2))
    er = sum(2*sum(comb(l,j) for l in B)*d**j for j in range(J+1))/S
    rem = sum(comb(l,J+1)*R**k/factorial(k) for k,l in enumerate(B))*d**(J+1)
    total = pn*(tail+er+rem)
    if total >= slack:
        return 'Taylor'
    for j in range(J+1):
        err = convolution_error(A,P,lam,j)
        total += d**j*err/(S*S)
        if total >= slack:
            return 'degree '+str(j)
    Y = (1+total)/(r*low)
    if Y**80*3*R*F(80,79)>=1:
        return 'graph'
    return None


def cover(a,b,depth=0):
    mid = (a+b)/2
    why = test(a,b)
    if why is None:
        yield a,b
        return
    if depth >= 18:
        raise ArithmeticError(f"inconclusive interval {a} {b} for {why}")
    yield from cover(a,mid,depth+1)
    yield from cover(mid,b,depth+1)


def main():
    accepted = []
    for (x,g),(y,h) in zip(KNOTS,KNOTS[1:]):
        batch = list(cover(F(x),F(y)))
        accepted.extend(batch)
        print(x,y,len(batch),min(b-a for a,b in batch),flush=True)
    need(accepted[0][0]==0 and accepted[-1][1]==32 and
         all(b==c for (a,b),(c,d) in zip(accepted,accepted[1:])), 'incomplete arc')

    need(len(accepted)==252, "unexpected partition")
    for i,key,reason in ((0,'multiplier','degree 0'),(80,'direction','slack'),(-1,'scale','slack')):
        a,b = accepted[i]
        need(test(a,b,key)==reason, 'wrong control result for '+key)
    print(len(accepted),'closed intervals, entire arc verified, three controls rejected.')


if __name__=='__main__':
    main()
