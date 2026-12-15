"""Independent rational checks of the moment, horizontal, vertical and corner bounds."""
from fractions import Fraction as Q
from math import comb, factorial, isqrt, prod


def require(cond):
    if not cond:
        raise ArithmeticError("failed independent inequality")


def sqrt_lo(z, units=10**11):
    return Q(isqrt(z.numerator*units**2//z.denominator), units)


def sqrt_hi(z):
    return sqrt_lo(z)+Q(1,10**11)


def moments():
    # binomial coefficients of sqrt(1-z), in absolute value
    def b(k):
        return Q(comb(2*k-2,k-1), k*2**(2*k-1))
    n = 64
    d,e = [],[]
    for i in range(1,n+1):
        w = (4**i*factorial(i))**2
        a = Q(prod(4*j+1 for j in range(i))**2,w)
        f = Q(prod(4*j-1 for j in range(i))**2,w)
        d.append((b(2*i)-a)/2)
        e.append((b(2*i-1)+b(2*i)-f)/2)
        require(0 < e[-1]/10 <= d[-1] <= 9*e[-1]/50)
        if i>=5:
            require(a/b(2*i)>Q(7,10) and f<=Q(9,25)*a)
    c = Q(comb(4*n,2*n),2**(4*n))
    r = a/b(2*n)
    bound = r*2*n/(2*n-1)
    require(bound<Q(77,100))
    require(sum(d)+(1-bound)*(c-b(2*n+1))/4>=Q(".0562"))
    require(sum(e)+c/2<=Q(".4608"))
    # Additional inequalities used in the derivative proof.
    require(sum(d)+(1-r)*c/4<=Q(".057"))
    require(sum(e)+c*(2-Q(9,25)*bound)/4>=Q(".452"))
    require(2*(Q(1,10)+Q(3,14))**2 < Q(".445")**2)
    for z in [Q(1,5),Q(1)]:
        require(Q("3.14")*(Q(".17")*z-Q(".026"))>Q(".445")*z*z)
    h = Q(".96")**2
    require(sum(v*h**i for i,v in enumerate(d)) > Q(".0463"))
    require(sum(v*h**i for i,v in enumerate(e))+c*h**n/2 < Q(".384"))
    print("Moment and derivative inequalities passed at 64 terms")


def horizontal(m=44,n=112):
    # Here and in corner, n is even. Both p^2+q^2 and g^2
    # have extrema on the t-grid at the endpoints of each cell.
    worst = []
    for i in range(m):
        l,r = Q(i,m),Q(i+1,m)
        total = Q(0)
        for j in range(n):
            a,b = Q(j,n),Q(j+1,n)
            p,q = a*a,(1-a)**2
            P,Q1 = b*b,(1-b)**2
            den = [p*p+q*q,P*P+Q1*Q1]
            num = 5*P-6*Q1
            t = min(b,max(a,(1+r)/(1+2*r)))
            up = -1/(4*max(2*p+q,2*P+Q1))
            up += max(num/(8*v) for v in den)
            up += 1/(t*t+(1+1/r)*(1-t)**2)
            up -= (p*p/den[0])*l/(2*max(q+l*p,Q1+l*P))
            small = Q1/(Q1+r*P)
            large = q/(q+l*p)
            total += max(up*small,up*sqrt_hi(large))
        worst.append(total/n)
    require(max(worst)<0)
    print("Horizontal upper, rounded up in millionths", -((-max(worst)*10**6)//1))


def corner(m=22,n=272):
    worst = []
    for i in range(m):
        l,r = Q(21*i,1000*m),Q(21*(i+1),1000*m)
        lo = Q(".39")
        total = Q(0)
        for j in range(n):
            a,b = Q(j,n),Q(j+1,n)
            p,q = a*a,(1-a)**2
            P,Q1 = b*b,(1-b)**2
            low = min(p*p+q*q+2*lo*l*p*q,P*P+Q1*Q1+2*lo*l*P*Q1)
            high = max(p*p+q*q+2*r*p*q,P*P+Q1*Q1+2*r*P*Q1)
            t = min(b,max(a,1/(1+2*lo*l)))
            ml = Q1/(Q1+r*P)
            neg = -ml*((1-t)**2+2*lo*l*t*t)/(high+P*sqrt_hi(high))
            num = P-lo*Q1-(1+2*lo**2)*l*P
            pos = max(num*sqrt_hi((q/(q+lo*l*p))**3)/low,num*ml*ml/high)
            total += neg+pos
        worst.append(total/n+2*sqrt_hi(r))
    require(max(worst)<-Q(".018"))
    print("Corner upper, rounded up in millionths",-((-max(worst)*10**6)//1))


def vertical(m=500,n=640):
    # Exact maxima in w of the subtracted fraction at the left R.
    # Its derivative in w^2 changes sign at R/(2-R).
    unit = 10**12
    num = n*n
    worst = []
    for j in range(m//5,2*m):
        hi = j+1
        p = 4*m*m-j*j
        val = 0
        for i in range(n):
            lo2 = i*i
            hi2 = (i+1)**2
            val += unit*(m-hi)*num//(hi*num+(m-hi)*hi2)
            if lo2*(2*m-j)<=j*num<=hi2*(2*m-j):
                val -= (unit*(2*m-j)+2*j-1)//(2*j)
            else:
                q = hi2 if hi2*(2*m-j)<j*num else lo2
                a = (p*q-j*j*num)*num
                b = j*j*num*num+p*q*q
                val -= (unit*a+b-1)//b
        require(val>0)
        lower = Q(2*val,n*unit)*sqrt_lo(Q(j,m))
        # One affine majorant for all z>=.1 is the larger of
        # the two secant pieces, as the right slope is larger.
        z = Q(hi,2*m)
        for D,E,S in [(562,4608,Q(1)),(463,3840,Q(".96"))]:
            if S==1 and 5*j>=2*m:
                continue
            z0 = Q(".18")
            F = lambda t: Q(22,70000)*(E*t-D)
            require(F(z0)/Q(".08") < Q(22,70000)*E)
            target = max(F(z),F(z0)*(z-Q(".10"))/Q(".08"))
            diff = lower-min(S*S,Q(2*m-j,j)**2)*target
            worst.append(diff)
        # Stronger checks under the derivative proof.
        if 5*j>=2*m:
            require(lower>(Q(1,4) if j>=m else 0))
    require(min(worst)>0)
    print("Vertical slack, rounded down in millionths",min(worst)*10**6//1)


if __name__=="__main__":
    moments()
    horizontal()
    corner()
    vertical()
