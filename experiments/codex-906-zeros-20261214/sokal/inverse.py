"""Exact exterior test for the third Euler derivative of the reciprocal root.

Only proposals use floating point. All acceptance and covering decisions
use integers and fractions. Companion to the least-zero contour certificate.
"""
from fractions import Fraction as F
from math import factorial


S = 1 << 192
K, L, J = 64, 10, 30
DEGREE = 256
KNOTS = [(0,96),(1,96),(2,112),(4,156),(8,244),(12,329),(16,407),
         (20,484),(24,560),(28,640),(32,716)]
FACT = [factorial(j) for j in range(K+1)]
TRI = [k*(k-1)//2 for k in range(K+1)]


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def radius(t):
    for (a,x),(b,y) in zip(KNOTS,KNOTS[1:]):
        if a <= t <= b:
            return (x+(y-x)*(t-a)/F(b-a))/100
    raise ValueError(t)


def center(a,b):
    m = (a+b)/2
    p,r = m.as_integer_ratio()
    q = p*p-r*r, -2*p*r
    qd = p*p+r*r
    delta = (b-a)/(1+a*a)
    d = -((-S*delta.numerator)//delta.denominator)
    return q, qd, d


def cmul(u,v):
    x,y = u
    a,b = v
    return x*a-y*b,x*b+y*a


def div(u,v):
    x,y = u
    a,b = v
    d = a*a+b*b
    return S*(x*a+y*b)//d,S*(y*a-x*b)//d


def norm(z):
    return abs(z[0])+abs(z[1])


def coeff(j, k, d, poly, row):
    # Recurrence for a_k exp(i b_k d v + k P(v)) at degree j.
    x,y = 0,0
    for r in range(1,min(j,L)+1):
        a,b = poly[r]
        a *= k
        b *= k
        if r == 1:
            b += TRI[k]*d
        c,e = row[j-r]
        x += r*(a*c-b*e)
        y += r*(a*e+b*c)
    return x//(S*j),y//(S*j)


def propose(q,qd,d):
    # A short approximate Newton solve, then formal log-series inversion.
    w = complex(q[0]/qd,q[1]/qd)
    z = .368/(1-w)+.683/(1-w)**(1/3)-.08
    for _ in range(12):
        u,v,y,fac = 1,0,1,-z
        for k in range(1,K+1):
            y *= fac/k
            fac *= w
            u += y
            v += k*y
        z -= z*u/v
    Z = int(z.real*S),int(z.imag*S)
    for _ in range(3):
        rows = [[(S,0)]]
        fac = -Z[0],-Z[1]
        x,y,u,v = S,0,0,0
        for k in range(1,K+1):
            a,b = cmul(fac,rows[-1][0])
            a //= k*S
            b //= k*S
            x += a
            y += b
            u += k*a
            v += k*b
            rows.append([(a,b)])
            a,b = cmul(fac,q)
            fac = a//qd,b//qd
        a,b = div(cmul(Z,(x,y)),(u,v))
        Z = Z[0]-a//S,Z[1]-b//S
    poly = [(0,0)]*(L+1)
    for j in range(1,L+1):
        x,y = 0,0
        for k,row in enumerate(rows):
            a,b = coeff(j,k,d,poly,row)
            x -= a
            y -= b
        poly[j] = div((x,y),(u,v))
        for k,row in enumerate(rows):
            row.append(coeff(j,k,d,poly,row))
    return Z,poly


def moments(q,qd,d,Z,poly):
    # Componentwise floors of exact Gaussian rational powers for j=0.
    # Keep all moment polynomials as pairs of integers scaled by S.
    polys = [[(0,0)]*(J+1) for _ in range(5)]
    v,vd = (1,0),1
    step,sd = (-Z[0],-Z[1]),S
    for k in range(K+1):
        row = [(v[0]*S//vd,v[1]*S//vd)]
        for j in range(1,J+1):
            row.append(coeff(j,k,d,poly,row))
        for r in range(5):
            h = k**r
            polys[r] = [(x+h*u,y+h*w) for (x,y),(u,w) in zip(polys[r],row)]
        if k < K:
            v = cmul(v,step)
            vd *= sd*(k+1)
            step = cmul(step,q)
            sd *= qd
    return polys


def polynomial_times(p,q):
    out = [(0,0)]*(len(p)+len(q)-1)
    for j,a in enumerate(p):
        for k,b in enumerate(q):
            x,y = cmul(a,b)
            u,v = out[j+k]
            out[j+k] = x+u,y+v
    return out


def derivative(p):
    return [(j*a,j*b) for j,(a,b) in enumerate(p) if j]


def third_poly(poly):
    f = derivative(poly)
    g = derivative(f)
    h = derivative(g)
    cubic = polynomial_times(polynomial_times(f,f),f)
    w = [(-a,-b) for a,b in cubic]
    for term,scale in [(h,-S*S),(polynomial_times(f,g),3*S)]:
        for j,(a,b) in enumerate(term):
            x,y = w[j]
            w[j] = x+scale*a,y+scale*b
    return w


def test(a,b,damage=False,show=False):
    q,qd,d = center(a,b)
    if d*64 > S:
        return 'width'
    Z,poly = propose(q,qd,d)
    if damage:
        poly[3] = 0,0
    need(poly[0] == (0,0) and len(poly) == L+1, 'bad proposal')
    R = radius(a)
    p = F(sum(map(norm,poly)),S)
    p1 = F(sum(map(norm,derivative(poly))),S)
    p2 = F(sum(map(norm,derivative(derivative(poly)))),S)
    p3 = F(sum(map(norm,derivative(derivative(derivative(poly))))),S)
    z2 = F(Z[0]**2+Z[1]**2,S*S)
    if not (0 < z2 < R*R and R <= 8 and max(p,p1,p2,p3) < 1):
        return 'radius'
    if TRI[K]*d + K*p1*S > 32*S:
        return 'rounding'
    p8 = sum(norm(c)*8**j for j,c in enumerate(poly))
    if p8 > 2*S:
        return 'Cauchy radius'
    # Cauchy majorants on |v|=8 using exp(x) <= 2^ceil(3x/2).
    cauchy = [0]*5
    for k in range(K+1):
        power = (3*(8*TRI[k]*d+k*p8)+2*S-1)//(2*S)
        val = (1 << power) * R**k/FACT[k]
        for j in range(5):
            cauchy[j] += k**j * val

    polys = moments(q,qd,d,Z,poly)
    bounds = {}
    for j in range(5):
        for i in range(min(3,4-j)+1):
            base = F(sum(FACT[h]//FACT[h-i]*norm(polys[j][h])
                         for h in range(i,J+1)),S)
            err = (K+1)*K**j*(J+1)*J**i * F(1 << (J+33),S)
            trunc = cauchy[j]*F(2*(J+1)**i,8**(J+1))
            tail = F(10*(K+1)**(2*i+j)*8**(K+1),FACT[K]*(K+1))
            bounds[i,j] = base+err+trunc+tail
    lead = polys[1][0]
    lower = F(max(map(abs,lead))+norm(lead),S)-bounds[0,1]
    if lower <= 0:
        return 'leading derivative'
    u = 3*bounds[0,0]/lower
    if p+u >= 1 or z2 >= R**2*(1-p-u)**2:
        return 'root radius'
    big = 1 << 60
    if u*big >= lower/2:
        return 'implicit disk'
    def B(i,j):
        return bounds[i,j]+u*bounds[i,j+1]+u*u*big

    delta = lower/2
    u1 = B(1,0)/delta
    u2 = (B(2,0)+2*B(1,1)*u1+B(0,2)*u1*u1)/delta
    u3 = (B(3,0)+3*B(2,1)*u1+3*B(1,2)*u1**2+B(0,3)*u1**3
          +3*(B(1,1)+B(0,2)*u1)*u2)/delta
    change = u3+3*u1*p2+3*(p1+u1)*u2+(p1+u1)**3-p1**3
    w = third_poly(poly)
    wx,wy = w[0]
    leading = F(wx*Z[1]-wy*Z[0],S**4)/z2
    err = (F(sum(map(norm,w[1:])),S**3)+change+(p+u)*F(norm(w[0]),S**3))/(1-p-u)
    err *= F(S,max(map(abs,Z)))
    lower_d3 = (leading-err)*F(S,d)**3
    lift = 1-F(1+b*b,DEGREE)-F(7,2)*(b*b-1)/(1+b*b)
    if show:
        print(f"{float(a):.5f}..{float(b):.5f} d3={float(leading*F(S,d)**3):+.4g} "
              f"uncertainty {float(err*F(S,d)**3):.3g} lift {float(lift):.3g} "
              f"u={float(u):.2g}",flush=True)
    if lower_d3+lift <= 0:
        return 'derivative'
    return None


def cover(a,b,depth=0):
    why = test(a,b)
    if why is None:
        yield a,b
        return
    if depth >= 16:
        test(a,b,show=True)
        raise ArithmeticError(f"inconclusive {a} {b} for {why}")
    m = (a+b)/2
    yield from cover(a,m,depth+1)
    yield from cover(m,b,depth+1)


def finite():
    # B=1-1/Z, Z=1/(1-B), from E_q(-Z)=0 divided by Z.
    # Every degree n is stored after multiplication by scale[n].
    scale = []
    for n in range(DEGREE):
        r = 1
        for j in range(2,K+1):
            if TRI[j] > n:
                break
            r *= j**(n//TRI[j])
        scale.append(r)
    top = max(j for j in range(K+1) if TRI[j] < DEGREE)
    need(top < K,'incomplete finite range')
    powers = [[1] for _ in range(top)]
    B = [0]
    for n in range(1,DEGREE):
        v = 0
        for k in range(2,top+1):
            j = n-TRI[k]
            if j >= 0:
                w,r = divmod(scale[n],scale[j]*FACT[k])
                need(r==0,'bad factorial denominator')
                v += (-1)**k*w*powers[k-1][j]
        need(v>0, f'nonpositive reciprocal correction at {n}')
        B.append(v)
        row = [0]
        for j in range(1,n+1):
            w,r = divmod(scale[n],scale[j]*scale[n-j])
            need(r==0,'bad product denominator')
            row.append(B[j]*w)
        powers[0].append(0)
        for k in range(1,top):
            powers[k].append(powers[k-1][n]+sum(
                row[j]*powers[k][n-j] for j in range(1,n+1)))
    need([F(B[n],scale[n]) for n in range(1,4)]==[F(1,2),F(1,4),F(1,12)],
         'unexpected first coefficients')
    print('positive coefficients of 1-1/Z at degrees 1 through',DEGREE-1,flush=True)


def main():
    finite()
    accepted = []
    for (x,_),(y,_) in zip(KNOTS,KNOTS[1:]):
        batch = list(cover(F(x),F(y)))
        accepted.extend(batch)
        print(x,y,len(batch),min(b-a for a,b in batch),flush=True)
    need(accepted[0][0]==0 and accepted[-1][1]==32 and
         all(b==c for (a,b),(c,d) in zip(accepted,accepted[1:])), 'incomplete cover')
    for a,b in accepted[::max(1,len(accepted)//3)]:
        need(test(a,b,damage=True) is not None,'undetected missing third term')
    print(len(accepted),'intervals passed, controls rejected')


if __name__=='__main__':
    main()
