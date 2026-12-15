"""Exact arithmetic checks for the degree-nine construction. Python 3.9+."""
from fractions import Fraction as F
from math import comb

# Gaussian rationals as (real, imaginary)
def add(z,w):
    return z[0]+w[0], z[1]+w[1]

def mul(z,w):
    return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]

def scale(t,z):
    return z[0]*t,z[1]*t

def norm2(z):
    return z[0]**2+z[1]**2

def power(z,k):
    v=(1,0)
    for _ in range(k):
        v=mul(v,z)
    return v

def require(test):
    if not test:
        raise ArithmeticError('inequality failed')

# H(t)=P(it).  Store its coefficient array from degree 0 through 9.
R=[0,-505702327944,-2298728544593,-3901834538099,-2170688530546]
B=[0,-111,-300,9,267]
H=[(F(b,10**9),F(r,10**12)) for b,r in zip(B,R)]+[(0,0)]*4+[(0,1)]

def expansion(a):
    out=[]
    for k in range(10):
        v=(0,0)
        for j in range(k,10):
            v=add(v,scale(comb(j,k),mul(H[j],power(a,j-k))))
        out.append(v)
    return out

# Absolute derivative majorants using l1 on complex coefficients.
for d,bound in [(2,350),(3,1700)]:
    D=H
    for _ in range(d):
        D=[scale(i,c) for i,c in enumerate(D)][1:]
    require(sum((abs(x)+abs(y))*F(121,100)**k for k,(x,y) in enumerate(D))<bound)

A=[(1195581625,0),(521136730,10**9),(521136730,-10**9),
   (-528607384,730000000),(-528607384,-730000000),
   (-547106043,0),(-447836203,0),(-185698070,0)]
A=[scale(F(1,10**9),a) for a in A]
bounds=[(2,180),(3,118),(3,118),(2,23),(2,23),
        (F(6,100),F(6,10)),(F(7,100),F(4,10)),(F(6,1000),F(11,10))]
for i,(a,(u,v)) in enumerate(zip(A,bounds)):
    require(norm2(a)<F(6,5)**2)
    require(all(norm2(add(a,scale(-1,b)))>F(1,100)**2 for b in A[:i]))
    T=expansion(a)
    require(norm2(T[1])<(u*F(1,10**6))**2)
    require(norm2(scale(2,T[2]))>v*v)
    require((u+F(17,10000))<v)
    y=10**9*T[0][0]
    require(y < -F(49,100) if i<7 else 10<y<11)
print('PASS  8 critical discs')

# Lower bound each coefficient of Re H(a+t*d), d=-i or d=(sqrt(3)+i)/2.
# d^k is periodic modulo 12. The table gives twice its real part.
short,long=F(173205,10**5),F(173206,10**5)
require(short**2 < 3 < long**2)
twocos=[(2,2),(short,long),(1,1),(0,0),(-1,-1),(-long,-short),
        (-2,-2),(-long,-short),(-1,-1),(0,0),(1,1),(short,long)]
def lower(a,b):
    return min(a*b[0],a*b[1])

T=expansion(A[-1])
L=[10,-6,0,2200000000,0,0,0,-1250000000,0,1000000000]
M=[10,-6,490000000,2200000000,1900000000,-75000000,0,
   620000000,-1450000000,1000000000]
for k,(x,y) in enumerate(T):
    require(10**9*mul((x,y),power((0,-1),k))[0] >= L[k])
    b=(lower(x,twocos[k])+lower(-y,twocos[(3-k)%12]))*F(1,2)
    require(10**9*b >= M[k])
print('PASS  2 positive rays')
