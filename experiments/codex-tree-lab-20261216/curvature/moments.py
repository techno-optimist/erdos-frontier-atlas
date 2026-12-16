"""Alternate #993 check by integrating a single power series. No quadrature."""
from fractions import Fraction as F
import json

K = 800
Z = 1 << 640
T = 8


def require(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


class Ball:
    """(m +/- w) / Z."""

    __slots__ = 'm', 'w'

    def __init__(self, m, w=0):
        require(type(m) is int and type(w) is int and w >= 0, 'ball data')
        self.m, self.w = m, w

    def __add__(self, y):
        return Ball(self.m+y.m, self.w+y.w)

    def __neg__(self):
        return Ball(-self.m, self.w)

    def __sub__(self, y):
        return self + (-y)

    def __mul__(self, y):
        err = self.w*(abs(y.m)+y.w) + y.w*abs(self.m)
        return Ball((self.m*y.m)//Z, err//Z+2)

    def inv(self):
        m, w = self.m, self.w
        require(abs(m) > w, 'singular')
        return Ball(Z**2//m, Z**2*w//(abs(m)*(abs(m)-w))+2)

    def bounds(self):
        return F(self.m-self.w, Z), F(self.m+self.w, Z)

    def within(self, lo, hi):
        a, b = self.bounds()
        return F(lo) < a <= b < F(hi)

    def times(self, a, b=1):
        require(type(a) is int and type(b) is int and b > 0, 'scale')
        return Ball((a*self.m)//b, (abs(a)*self.w)//b+2)


ONE = Ball(Z)


def dot(X, Y, k):
    """Coefficient k of XY. Unavailable terms are zero."""
    m = w = 0
    for i in range(max(0,k+1-len(Y)),min(k+1,len(X))):
        x, y = X[i], Y[k-i]
        m += x.m*y.m
        w += x.w*(abs(y.m)+y.w) + abs(x.m)*y.w
    return Ball(m//Z,w//Z+2)


def tree_data(d):
    # Independent enumeration of the terminal graph, explicit edge lists.
    if d == 2:
        parent = list(range(7))
    else:
        # 0-1, 1-2-3 and 1-4, 4-5 and 4-6, 6-7-8 and 6-9-10.
        parent = [0,1,2,1,4,4,6,7,6,9]
    coeff = [[0]*(2*d+1) for _ in range(2)]
    for mask in range(1 << (len(parent)+1)):
        if not any((mask >> (j+1)) & (mask >> k) & 1 for j,k in enumerate(parent)):
            coeff[mask&1][bin(mask).count('1')] += 1
    require(min(row[-1] for row in coeff) > 0, 'terminal maximum')
    def poly(row, l):
        v = 0
        for x in row[::-1]:
            v = v*l+x
        return v
    def sign(l):
        f, g = [poly(row,l) for row in coeff]
        return g*(g+f)**d-l*f**(d+1)
    x = 79 if d == 2 else 56
    require(sign(x)>0>sign(x+1),'bracket')
    for j in range(1,641):
        x = 2*x
        if sign(F(x+1,1<<j)) >= 0:
            x += 1
    lam = Ball(x,1)
    lo, hi = lam.bounds()
    require(sign(lo)>0>sign(hi), 'root')
    data=[]
    for row in coeff:
        v, w, s = Ball(0), Ball(0), ONE
        for i,c in enumerate(row):
            v, w, s = v+s.times(c), w+s.times(i*c), s*lam
        data.append((v,w*v.inv()))
    (f,m0),(g,m1) = data
    p = g*(f+g).inv()
    a = p.times(d)
    q = p*(ONE+p).inv()
    require((p*a).within('1.23','1.35'), 'variance')
    require((m1-m0-(ONE+a).inv()).within('-.35','-.30'),'projection')
    if d == 2:
        theta = (m0+q*(m1-m0)+q).times(3,14)
        require(theta.within('.934555628','.934555629'),'rank')
    if d == 3:
        # Propagate log-derivatives of root-excluded and total partition functions.
        # d0, dZ are the respective log-derivatives with respect to log lambda.
        d0, dZ, ratio = Ball(0), lam*(ONE+lam).inv(), (ONE+lam).inv()
        for k in (1,6,4,3,5,4):
            odds = lam
            for _ in range(k):
                odds = odds*ratio
            ratio = (ONE+odds).inv()
            absent = dZ.times(k)
            present = ONE+d0.times(k)
            d0, dZ = absent, ratio*absent+(ONE-ratio)*present
        require(dZ.within('1502.787279244','1502.787279245'),'rank shifter')
        require((present-absent).within(13,15),'conditional shift')
    return p, q, a


def series(d, p, q, a):
    # X, Y and V are ordinary Taylor coefficients of the two conditional
    # generating functions and the child mixture, scaled at argument T.
    X, Y = [ONE,-q.times(T)], [ONE,(ONE-q).times(T)]
    V = [ONE,(p-q).times(T)]
    XS, VS = [ONE,X[1].times(2)], [ONE,V[1].times(2)]
    factor = -a.inv()
    power = factor
    for k in range(2,K+1):
        power = power*factor
        # Missing k-th input coefficients give the nonlinear parts of X^d,V^d.
        nonlinear_x = dot(X, X if d == 2 else XS, k)
        nonlinear_v = dot(V, V if d == 2 else VS, k)
        if d == 3:
            nonlinear_x = nonlinear_x+dot(X,X,k)
            nonlinear_v = nonlinear_v+dot(V,V,k)
        b = power.times(d)
        # Xk = b*((1-p)*Xk+p*Yk) + power*nonlinear_v
        # Yk = b*Xk + power*nonlinear_x
        Xk = (power*(nonlinear_v+b*p*nonlinear_x))*(ONE-b*(ONE-p+p*b)).inv()
        Yk = b*Xk+power*nonlinear_x
        Vk = (ONE-p)*Xk+p*Yk
        X.append(Xk)
        Y.append(Yk)
        V.append(Vk)
        XS.append(dot(X,X,k))
        VS.append(dot(V,V,k))
    def combine(A, S, k):
        return dot(A,S,k) if d==2 else dot(S,S,k)
    return X,Y,[(ONE-q)*combine(V,VS,k)+q*combine(X,XS,k) for k in range(K+1)]


def evaluate(row, j):
    # At imaginary argument i*j/256, separate real and imaginary coefficients.
    real, imag = Ball(0), Ball(0)
    for k in range(K,-1,-1):
        real,imag = row[k]-imag.times(j,256),real.times(j,256)
    return real,imag


def verify(d):
    p,q,a=tree_data(d)
    X,Y,U=series(d,p,q,a)
    # Bound the tail on radius 8 by the absolute moment series at radius 12.
    bound = F(23 if d==2 else 34,100)
    require((p*a-ONE).bounds()[0] > bound,'mgf')
    exponent = (d+1)*(12+F(12**2,8)/bound)
    require(exponent < 280 and 2*F(11,4)**280*F(2,3)**(K+1) < F(1,10**12),'series remainder')
    require(a.within('1.57','1.58') if d==2 else a.within('2.01','2.02'),'scale')
    steps = 2 if d==2 else 1
    upper = F(158 if d==2 else 202,100)
    u = F(102,32)
    require(u*upper**steps<T and u*upper < 7,'tail coverage')
    for j in range(102,225):
        for row in (X,Y):
            re,im=evaluate(row,j)
            require((re*re+im*im).bounds()[1] < F(23,100)**2,'tail seed')
    require(F(23,100)+F(2,64)+F(1,10**12)<F(27,100),'seed extension')
    first = F(27,100)**((d+1)*d**steps)
    require(upper**3*first < F(1,2),'tail ratio')
    error = 2*(upper*T)**3*first/3 + F(T**3,10**12)
    vals=[]
    for j in range(3):
        integ=Ball(0)
        for k,c in enumerate(U):
            if (k-j)%2==0:
                sign=1 if (k-j)%4==0 else -1
                integ+=c.times(sign*T**(j+1),k+j+1)
        eps=error*Z
        vals.append(integ + Ball(0,eps.numerator//eps.denominator+1))
    f,g,h=vals
    require(f.within('.53','.61') and g.within(0,'.014') and h.within('.0015','.038'),'curvature')
    require((f*h-g*g).within('.0005','.03'),'positive sign')
    return [[(lo*10**7)//1, -((-hi*10**7)//1)] for lo,hi in (v.bounds() for v in vals)]


if __name__=='__main__':
    print(json.dumps({"pi_f_times_10_7":{d:verify(d) for d in (2,3)}}))
