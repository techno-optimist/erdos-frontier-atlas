"""Exact exterior tests for the second and third Euler derivatives.

Only proposals use floating point. All acceptance and covering decisions
use integers and fractions. Companion to the least-zero contour certificate.
"""
from fractions import Fraction as F
from math import factorial


S = 1 << 192
K, L, J = 64, 10, 30
COS = (-70,-1,-26,2,-30,21,-47,30,-20)
RECIP = (-1255,-238,-1002,18,-843,463,-760,470,-223,287,
         -348,734,-161,0,475,0,315,-64,354,-48,486,-254,
         383,-157,403,-158,204,-60,136,-45,99)
LOG = (-596,-161,-378,-354,148,-783,473,-647,195,-464,
       507,-776,426,-227,71,-160,173,-70,162,24)
UPPER = (10199,58306,51425,82836,49255,65397,77281,23018,83157,24273,
         88822,-20910,98084,23219,31113,30769,40675,34038,20274,37112,
         -4252,59895,-10240,50391,-25352,52736,-17461,41285,-19847,35232,
         -18149,21755,-7529,14150,-10445,8160,-6194,-3264,1382,-10105,
         1786,-14048,2174,-17527,3264,-19506,2160,-19118,461,-18954,
         -1203,-17275,-2873,-15522,-4564,-13158,-6196,-10883,-7253,-8658,
         -7811,-6387,-8151,-4458,-7661,-2953,-6940,-1464,-5937,-290,
         -4564,613,-3107,1410,-1637,2061,-177,2567,1167,2985,
         2318,3298,3255,3511,3932,3621,4373,3639,4539,3552,
         4463,3351,4170,3042,3690,2637,3068,2143,2356,1593,
         1604,995,799,299)
LAMBDA = F(380459234,86506785)
RAD = (39,39,49,62,75,88,101,114,127)


def outer(t):
    i = min(7,int(t//4))
    return (RAD[i]+(t-4*i)*(RAD[i+1]-RAD[i])/F(4))/16


def guess(t):
    nodes = [(0,2.356,0),(.125,2.01,.31),(.25,1.82,.19),(.5,1.80,.03),
             (1,1.67,-.09),(2,1.61,-.45),(4,1.66,-1.06),(8,1.84,-2.06),
             (12,1.99,-2.97),(16,2.13,-3.84),(24,2.36,-5.51),(32,2.55,-7.14)]
    for (a,x,y),(b,u,v) in zip(nodes,nodes[1:]):
        if a <= t <= b:
            return complex(x,y)+complex(u-x,v-y)*((t-a)/(b-a))
    raise ValueError(t)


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


def propose(q,qd,d,second=None):
    # A short approximate Newton solve, then formal log-series inversion.
    w = complex(q[0]/qd,q[1]/qd)
    z = .368/(1-w)+.683/(1-w)**(1/3)-.08
    if second is not None:
        z = guess(second)/w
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


def projected(poly,W,degree,num,den,d,u,change):
    # K exp(P) W modeled by K (1+P+P^2/2) W.
    # W is stored at scale S^degree and d at scale S.
    need(poly[0]==(0,0),'nonzero exponential constant')
    e = polynomial_times(poly,poly)
    for j,(a,b) in enumerate(poly):
        x,y = e[j]
        e[j] = x+2*S*a, y+2*S*b
    e[0] = 2*S*S,0
    tau = F(sum(map(norm,poly)),S)+u
    need(tau<1 and degree in [2,3],'incorrect model')
    val = polynomial_times(e,W)
    divisor = 2*S*S*den*d**degree
    c = []
    for w in val:
        x,y = cmul(num,w)
        c.append(F(x if degree==2 else -y,divisor))
    e = (u+tau**3/6)*F(sum(map(norm,W)),S**degree)
    err = (change+e)*F(norm(num)*S**degree,den*d**degree)/(1-tau)
    return c,err


def branch(a,b,q,qd,d,second,damage,full=False):
    Z,poly = propose(q,qd,d,float((a+b)/2) if second else None)
    if damage and second:
        poly[2] = 0,0
    need(poly[0] == (0,0) and len(poly) == L+1, 'bad proposal')
    R = outer(a) if second else radius(a)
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
    if second:
        if z2*(1-p-u)**2 <= radius(b)**2:
            return 'first disk'
        t = F(d,S)+p+u
        if t>=1 or F(cmul(q,Z)[0], qd*S) <= F(norm(Z),S)*t/(1-t):
            return 'winding'
    u3 = (B(3,0)+3*B(2,1)*u1+3*B(1,2)*u1*u1+B(0,3)*u1**3
          +3*(B(1,1)+B(0,2)*u1)*u2)/delta
    Bpoly = poly[:]
    if second:
        Bpoly[1] = Bpoly[1][0],Bpoly[1][1]+d
        p1 += F(d,S)
        r = cmul(q,Z)
        multiplier = 2*qd*S
    else:
        r = Z
        multiplier = S
    change = u3+3*u1*p2+3*(p1+u1)*u2+(p1+u1)**3-p1**3
    W = third_poly(Bpoly)
    num = multiplier*r[0],-multiplier*r[1]
    den = r[0]**2+r[1]**2
    P = [(-a,-b) for a,b in Bpoly]
    C,E = projected(P,W,3,num,den,d,u,change)
    if full:
        return Z,poly,u,u1,u2,C,E
    return Z,poly,u,u1,u2,C[0],E+sum(map(abs,C[1:]))


def corrected(row,error,q,qd,d,table,scale):
    # Add the degree-seven Taylor polynomial of a trigonometric correction.
    need(len(row)>=8 and error>=0 and scale>0, "invalid projection")
    m = [0]*8
    tail = 0
    z,zd = (1,0),1
    for j,c in enumerate(table,1):
        z,zd=cmul(z,q),zd*qd
        powers = z[0],-z[1],-z[0],z[1]
        for i in range(8):
            m[i]=m[i]*qd+c*powers[i%4]*j**i
        tail+=abs(c)*j**8
    width=F(d,S)
    for i,v in enumerate(m):
        row[i]+=F(v,zd*scale*FACT[i])*width**i
    error+=F(tail,scale*FACT[8])*width**8
    return row[0]>sum(map(abs,row[1:]))+error


def test(a,b,damage=False):
    q,qd,d = center(a,b)
    if d*64 > S:
        return 'width'
    results = []
    for second in (False, True):
        z = branch(a,b,q,qd,d,second,damage,True)
        if isinstance(z,str):
            return z
        results.append(z)
    (U,X,t,t1,t2,L1,E1),(V,Y,u,u1,u2,L2,E2) = results
    need(len(L1)==len(L2),'polynomial degrees')
    low = [y-F(10,9)*x for x,y in zip(L1,L2)]
    if not corrected(low,E2+F(10,9)*E1,q,qd,d,RECIP,100):
        return 'reciprocal comparison'
    high = [LAMBDA*x-y for x,y in zip(L1,L2)]
    if not corrected(high,E2+LAMBDA*E1,q,qd,d,UPPER,10000):
        return 'upper comparison'

    t += u
    t1 += u1
    t2 += u2
    poly = [(x-a,y-b) for (x,y),(a,b) in zip(X,Y)]
    f = derivative(poly)
    g = derivative(f)
    p = F(sum(map(norm,poly)),S)
    p1 = F(sum(map(norm,f)),S)
    if p+t >= 1:
        return 'ratio'
    c = [F(a*S,d*d) for a,b in g]
    if not corrected(c,t2*F(S*S,d*d),q,qd,d,LOG,1000):
        return 'logarithm'
    change = t2 + t1*(2*p1+t1)
    W = polynomial_times(f,f)
    for j,(x,y) in enumerate(g):
        i,k = W[j]
        W[j] = i+x*S,k+y*S
    ratio = cmul(U,(V[0],-V[1]))
    scale = V[0]**2+V[1]**2
    c,err = projected(poly,W,2,ratio,scale,d,t,change)
    if not corrected(c,err,q,qd,d,COS,100):
        return 'sign'
    return None


def cover(a,b,depth=0):
    why = test(a,b)
    if why is None:
        yield a,b
        return
    if depth >= 16:
        raise ArithmeticError(f"inconclusive {a} {b} for {why}")
    m = (a+b)/2
    yield from cover(a,m,depth+1)
    yield from cover(m,b,depth+1)


def powers(f):
    # f=G=F/q, L=log(2G) and G'=G*L'. All entries are exact fractions.
    need(len(f)>len(LOG),'truncated logarithm')
    L = [F(0)]
    for n in range(1,len(f)):
        L.append((n*f[n]-sum(j*L[j]*f[n-j] for j in range(1,n)))/(n*f[0]))
    need([j for j,v in enumerate(L) if j and v<=0]==[6],'log signs')
    R = L[:11]
    need(R[1:]==[F(1,3), F(1,12), F(11,162), F(35,2592), F(47,1080),
         -F(407,116640), F(11677,408240), F(4247,3732480),
         F(1512487,113374080), F(97913,30233088)],'log start')
    # Positive terms of R^j for j=2,3 and the exact polynomial at degree six.
    row = [F(1)]
    coef = []
    for j in range(1,7):
        tmp = [F(0)]*(len(R)+len(row)-1)
        for i,x in enumerate(R):
            for k,y in enumerate(row):
                tmp[i+k] += x*y
        row = tmp
        need(j==1 or min(row[j:])>0,'log power coefficients')
        coef.append(row[6]/FACT[j])
    need(coef==[-F(407,116640), F(75317,4199040), F(85,31104),
                F(257,419904), F(1,23328), F(1,524880)],'threshold polynomial')
    def value(u):
        return sum(c*u**j for j,c in enumerate(coef))
    need(value(F(18886996,10**8))<0<value(F(18886997,10**8)),
         'threshold bracket')
    print('single negative log coefficient through',len(f)-1,
          'and threshold polynomial passed',flush=True)


def finite():
    # At degree zero Z1=1 and V=qZ2=2.
    N=max(len(RECIP),len(UPPER))
    Z = [[F(1)] for _ in range(K+1)]
    V = [[F(2**j)] for j in range(K+1)]
    f = [F(1,2)]
    for n in range(1,N+1):
        z=sum((-1)**k*Z[k][n-TRI[k]]/FACT[k] for k in range(2,K+1) if TRI[k]<=n)
        v=-int(n==1)-sum((V[1][i]*V[1][n-i] for i in range(1,n)), F(0))/2
        v-=sum((-1)**k*V[k][n-TRI[k-1]]/FACT[k] for k in range(3,K+1) if TRI[k-1]<=n)
        for table,x in ((Z,z),(V,v)):
            table[0].append(F(0))
            table[1].append(x)
            for j in range(2,K+1):
                table[j].append(sum(table[1][i]*table[j-1][n-i] for i in range(n+1)))
        f.append((z-sum(f[i]*V[1][n-i] for i in range(n)))/2)
    need(TRI[K-1]>N and N+1 >= len(COS),'truncated series')
    need(min(f)>0 and f[:3]==[F(1,2),F(1,6),F(5,72)],'ratio series')
    powers(f)
    g=[F(1)]
    for n in range(1,N+1):
        g.append(-sum(g[i]*V[1][n-i] for i in range(n))/2)
    h=[F(1)]
    for n in range(1,N+1):
        h.append(-sum(h[i]*Z[1][n-i] for i in range(n)))
    need(max(g[1:]) < 0,'reciprocal series')
    need(g[1:3]==[-F(1,6),-F(5,18)] and h[1:3]==[-F(1,2),-F(1,4)],
         'initial coefficients')
    need(max(9*g[i]-10*h[i] for i in range(3,N+1))<0,'strict comparison')
    need(LAMBDA*h[12]==g[12] and all(LAMBDA*h[j]<g[j]
         for j in range(1,N+1) if j!=12),'upper series')
    print('sharp upper comparison through',N,flush=True)
    print('strict comparison from degree 3 through',N,flush=True)
    print('negative coefficients of second reciprocal through',N,flush=True)
    print('positive coefficients of ratio at degrees 1 through',N+1,flush=True)


def main():
    finite()
    need([len(COS),len(RECIP),len(UPPER),len(LOG)]==[9,31,104,20],
         'wrong correction degrees')
    need(sum(map(abs,COS))==247 and sum(RECIP)==-789,'wrong corrections')
    H = F(13,32)
    log2 = sum(max(c,0)*j*j for j,c in enumerate(LOG,1))
    need(sum(LOG)==-2437 and log2==310067 and
         H**4*(2437+log2*H**6/2)/1000 < F(3,32),'log envelope')
    t2 = sum(F(c*j**2,100) for j,c in enumerate(RECIP,1))
    t4 = sum(F(c*j**4,100) for j,c in enumerate(RECIP,1))
    t6 = sum(F(max(c,0)*j**6,100) for j,c in enumerate(RECIP,1))
    need(t2/2 > H**6*t4/12 > 0 and
         F(789,100)+t2*H**6/2-t4*H**12/24+t6*H**18/720 < 26,
         'polynomial bound')
    need(247*H**4/100 < F(7,100) and 26*H**4 < F(3,4),'small overlap')
    # Lower bound for UPPER on [0,H^3] by degree 36, including
    # the zero odd term at 37, and a Lipschitz bound on each cell.
    terms=[F((-1)**j*sum(c*k**(2*j) for k,c in enumerate(UPPER,1)),
             10000*factorial(2*j)) for j in range(19)]
    err = F(sum(abs(c)*j**38 for j,c in enumerate(UPPER,1)),
            10000*factorial(38))*H**114
    err += F(sum(abs(c)*j for j,c in enumerate(UPPER,1)),10000)*H**3/2048
    for i in range(1024):
        x = ((2*i+1)*H**3/2048)**2
        p = 0
        for c in reversed(terms):
            p=p*x+c
        need(p-err>88,'upper envelope')
    accepted = []
    for (x,_),(y,_) in zip(KNOTS,KNOTS[1:]):
        batch = list(cover(F(x),F(y)))
        accepted.extend(batch)
        print(x,y,len(batch),min(b-a for a,b in batch),flush=True)
    need(accepted[0][0]==0 and accepted[-1][1]==32 and
         all(b==c for (a,b),(c,d) in zip(accepted,accepted[1:])), 'incomplete cover')
    for a,b in accepted[::max(1,len(accepted)//3)]:
        need(test(a,b,damage=True) is not None,'undetected missing quadratic term')
    print(len(accepted),'intervals passed, controls rejected')


if __name__=='__main__':
    main()
