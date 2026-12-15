"""Finite one-variable test for the two-component cover. Python 3.9+."""
from fractions import Fraction as F
from math import isqrt

N = 10**15
C = F(20,41)
s = 8*C*C-1
h2 = 1-s*s

def lower(x):
    return F(isqrt(x.numerator*N*N//x.denominator),N)

def upper(x):
    return lower(x)+F(1,N)

def logbounds(x):
    # x >= 1. Reduce to [1,2], then use 2*atanh((x-1)/(x+1)).
    k = 0
    if x < 1:
        raise ArithmeticError('bad log')
    while x > 2:
        x /= 2
        k += 1
    z = (x-1)/(x+1)
    t = z.numerator*N//z.denominator
    w = t
    r = 0
    for j in range(16):
        r += w//(2*j+1)
        w = w*t*t//(N*N)
    return (k*F(69314718055994,10**14)+F(2*r,N),
            k*F(69314718055995,10**14)+F(2*r+500,N))

def acosh_lower(x):
    return logbounds(x+lower(x*x-1))[0]

def check(a,b):
    # t in [a,b]. D is smallest at b, and (1-t)/2 largest at a.
    D = 1+s-upper(b*b-h2)
    l = (1-a)/2
    if D-2*l<=b:
        return False
    J = (acosh_lower(D/b)+2*acosh_lower((D-l)/b)+acosh_lower((D-2*l)/b))/4
    K = logbounds(2*C/a)[1]
    L = logbounds(4*C/(1-b))[1]
    return J>K and (J-K)**2>K*L

def verify(a,b,depth=0):
    if check(a,b):
        return 1
    if depth>24:
        raise ArithmeticError('failed interval')
    m=(a+b)/2
    return verify(a,m,depth+1)+verify(m,b,depth+1)

if __name__=='__main__':
    # Independently bound log(2) by a rational series and geometric tail.
    partial=sum(F(2,(2*j+1)*3**(2*j+1)) for j in range(16))
    tail=F(2,33*3**33)*F(9,8)
    if not F(69314718055994,10**14)<partial<partial+tail<F(69314718055995,10**14):
        raise ArithmeticError('log(2)')
    print('PASS',verify(lower(h2),2*C),'closed intervals')
