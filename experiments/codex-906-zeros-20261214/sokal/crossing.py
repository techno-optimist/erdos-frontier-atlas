"""Integer enclosures for the single crossing at the Airy scale.

No input files. Run with Python 3.9+. A floating seed for a cube root
is checked by exact integer inequalities. All decisions use integers.
"""
from math import factorial, prod
from fractions import Fraction as F
from functools import lru_cache

S = 10**37
UNIT = 10**15
CENTERS = (2338107410460, 4087949444131, 5520559828096,
           6786708090072, 7944133587121, 9022650853341)


def need(test):
    if not test:
        raise ArithmeticError("crossing certificate failed")


def cube(n):
    # Floor cube root. Start above, take Newton steps, check the result.
    x = max(1, int(n**(1/3))) * 2
    while x**3 > n:
        x = (2*x+n//(x*x))//3
    need(0 <= x and x**3 <= n < (x+1)**3)
    return x


def gamma(j):
    def partial(m):
        return sum(F(3 * 5**j * (-125)**k, factorial(k)*(3*k+j))
                   for k in range(m+1))
    return partial(509), partial(510)+F(1,10**50)


def beta():
    alpha = cube(3*S**3)
    g1,g2 = gamma(1),gamma(2)
    need(F(8,3)**125 > 10**50)
    need(g1[0]>0 and g1[0]>F(13,5) and 0<g2[0]<g2[1]<F(7,5))
    low = alpha*g2[0]/g1[1]
    high = (alpha+1)*g2[1]/g1[0]
    k = int(low)
    need(0<k<low<high<k+4<S)
    need(3**2*7**3*3**3 < 5**3*10**3)
    return k


def gaps():
    # Lower and upper integer bounds at scale UNIT for g_2,...,g_11.
    ds = []
    for j in range(1,12):
        if j <= 6:
            k = CENTERS[j-1]*1000
            ds.append((cube((k-100000)**3//2),cube((k+100000)**3//2)+1))
        else:
            t0,t1 = (F(v)*(j-F(1,4)) for v in ('3.14159265358979','3.14159265358980'))
            v0 = t0 + F(5,72)/t1 - F(1,10)/t0**3
            v1 = t1 + F(5,72)/t0 + F(1,10)/t0**3
            ds.append((cube(int(v0**2*9*UNIT**3/8)),cube(int(v1**2*9*UNIT**3/8))+1))
    out = [(a-ds[0][1],b-ds[0][0]) for a,b in ds[1:]]
    need(out[0][0]>1385*UNIT//1000 and out[0][1]<14*UNIT//10)
    need(out[-1][0]>=9*UNIT)
    # First nine gaps. For j >= 11 use the analytic tail in the note.
    need(sum(1/sum(F(a,UNIT)**k/factorial(k) for k in range(21))
             for a,_ in out[:-1]) < F(2,5))
    return out[:-1]


def words(gs):
    # Collapse permutations of repeated letters into multinomial coefficients.
    def build(start,lo,hi,counts):
        if counts:
            r = sum(counts)
            coeff = (-1)**(r-1)*factorial(r-1)
            coeff = F(coeff,prod(factorial(c) for c in counts))
            yield lo, hi, coeff
        for i in range(start,len(gs)):
            a,b = gs[i]
            if lo+a < 9*UNIT:
                cs = counts+[0]*(1+i-len(counts))
                cs[i] += 1
                yield from build(i,lo+a,hi+b,cs)
    return list(build(0,0,0,[]))


# Work with pairs representing real intervals divided by S.
def mul(x,y):
    a,b = x
    c,d = y
    z = (a*c,a*d,b*c,b*d)
    return min(z)//S, -(-max(z)//S)


def plus(x,y):
    return x[0]+y[0], x[1]+y[1]


def minus(x,y):
    return x[0]-y[1], x[1]-y[0]


def integer(n):
    return n*S,n*S


def scale(x,n,d=1):
    if n<0:
        return scale((-x[1],-x[0]),-n,d)
    return x[0]*n//d,-(-x[1]*n//d)


def inv(x):
    need(x[0]>0)
    return S*S//x[1], -(-S*S//x[0])


def check_truncation():
    for j in (0,1):
        t = F(12)**j
        for k in range(1,111):
            t *= F(33**2,3*k*(3*k+2*j-1))
        need(2*340*t*S < 1)
    need(F(22**180,factorial(180))*2*S < 1)


@lru_cache(maxsize=1024)
def endpoint(b,k):
    # b is an exact integer multiple of 1/S, from 0 < b <= 32.
    need(0<b<=32*S)
    a = cube(b*S*S)
    a = a,a+1
    x = mul(a,a)
    need(x[1]<12*S)
    power = mul((b,b),(b,b))
    def series(j):
        u = x if j else integer(1)
        v = u
        w = scale(u,j)
        for i in range(1,110):
            u = scale(mul(u,power),1,3*i*(3*i+2*j-1))
            v = plus(v,u)
            w = plus(w,scale(u,3*i+j))
        return plus(v,(0,1)), mul(plus(w,(0,1)),inv(x))
    p,dp = series(0)
    q,dq = series(1)
    beta0 = k,k+4
    A = minus(p,mul(beta0,q))
    B = minus(mul(beta0,dq),dp)
    need(A[0]>0 and B[0]>0)
    w = t = integer(1)
    for i in range(1,180):
        t = scale(mul(t,(b,b)),2,3*i)
        w = plus(w,t)
    decay = inv(plus(w,(0,1)))
    return a,mul(decay,A),mul(decay,B)


def pair(lo,hi,k):
    need(0<lo<=hi)
    if lo>=32*S:
        return (0,0),(0,0)
    end = min(hi,32*S)
    d = lo,end
    al,Al,Bl = endpoint(lo,k)
    ah,Ah,Bh = endpoint(end,k)
    a = al[0],ah[1]
    A = mul(mul(a,a),(Ah[0],Al[1]))
    B = mul(a,(Bh[0],Bl[1]))
    def line(n):
        return minus(scale(d,16),integer(n))
    h5 = plus(mul(line(14),A),mul(line(10),B))
    def poly(n,c):
        return plus(mul(minus(scale(d,128),integer(n)),d),integer(c))
    h8 = plus(mul(poly(352,140),A),mul(poly(320,80),B))
    if end<hi:
        def hull(x):
            return min(0,x[0]),max(0,x[1])
        return hull(h5),hull(h8)
    return h5,h8


def enclosure(ws,l,r,k):
    # b=G^3/(9 t^2) is decreasing in t. Arguments l,r are exact fractions.
    tail = S//10**7
    A = B = -tail,tail
    for gl,gh,c in ws:
        low = S*gl**3*r.denominator**2//(UNIT**3*9*r.numerator**2)
        high = 1+S*gh**3*l.denominator**2//(UNIT**3*9*l.numerator**2)
        a,b = pair(low,high,k)
        A = plus(A,scale(a,c.numerator,c.denominator))
        B = plus(B,scale(b,c.numerator,c.denominator))
    return A,B


def certify(ws,k):
    count = 0
    def visit(l,r,mode,level=0):
        nonlocal count
        A,B = enclosure(ws,l,r,k)
        if (mode==1 and A[0]>0 or mode==-1 and A[1]<0 or mode==0 and B[1]<0):
            count += 1
            return
        need(level<20)
        m = (l+r)/2
        visit(l,m,mode,level+1)
        visit(m,r,mode,level+1)
    u,v = F(675,1000),F(676,1000)
    visit(F(1,2),u,1)
    visit(u,v,0)
    visit(v,F(3,2),-1)
    print(len(ws),"word types,",count,"cells, unique crossing in (0.675,0.676)")
    # Omitting higher gaps changes the sign to the left of the crossing.
    t = F(13,20)
    need(enclosure(ws,t,t,k)[0][0]>0)
    need(enclosure(ws[:1],t,t,k)[0][1]<0)
    print("Rejected keeping just the first term at 0.65")


def main():
    check_truncation()
    certify(words(gaps()),beta())


if __name__=="__main__":
    main()
