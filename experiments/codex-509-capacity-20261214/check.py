"""Rational checking of the rounded table in cover.md, Python 3.9+."""
from fractions import Fraction as F
from math import isqrt

def need(b):
    if not b:
        raise ArithmeticError('bound failed')

def lower(x):
    s=10**12
    return F(isqrt(x.numerator*s*s//x.denominator),s)

def upper(x):
    return lower(x)+F(1,10**12)

# 3.14159 < pi < 3.14160, for example by Machin's identity
pi0,pi1=F('3.14159'),F('3.14160')
need((F('.5')+1/pi1)/upper(F(2))>F('.578'))
def at(k,j):
    return sum(F((-1)**i,k**(2*i+1)*(2*i+1)) for i in range(j+1))
need(pi0<16*at(5,7)-4*at(239,4))
need(pi1>16*at(5,8)-4*at(239,3))
x=F('.08')
need(F('.474') < F('.5')-x/(pi0*lower(1-x*x)))
need(F('.5')-x/pi1 < F('.475'))
need(F(1,8)*sum(F(1,4**(k-1)*k) for k in range(1,8))+F(1,8*4**7)*F(4,3)<F('.144'))
rows=[
    ('.25','0.70','.71','.345','.070','.095','.182'),
    ('.46','1.31','.58','.471','.095','.130','.149'),
    ('.50','1.454','.513','.4943','.0991','.1378','.1316'),
]
for i,row in enumerate(rows):
    t,d,u,c,a,b,w=map(F,row)
    p=[F(1,3),F('.475'),F('.5')][i]
    q_left=[F(1),F(2,3),F('.526')][i]
    j=2*lower(t*(1-t))/pi1
    need(2*(p-j)<t*(1-p)*d)
    need(q_left<2*u*u)
    z=t+d
    need(z/8<c*c)
    need(3*d/(8*upper(8*z))>b)
    need(4*(upper(F('.144'))-1/upper(F(8)))*upper(z)-b/3<a)
    need(8*upper(F(2))/(3*pi0)*u*u*F('.144')*upper(F('.144'))<w*w)
    need(a-b+w/upper(F(2))>0)
    need(c+a/4+w*5/(8*lower(F(2)))<F('.578'))
    need(c+(a-b)/4+w/lower(F(2))<F('.578'))
print('PASS  three rows, both endpoints, scalar bound < 0.578')
