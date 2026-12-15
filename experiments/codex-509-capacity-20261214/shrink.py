"""Elementary lower bounds used to truncate the ray weights."""
from fractions import Fraction as Q
from math import isqrt


def lower(x):
    return Q(isqrt(x*10**12//1),10**6)


def upper(x):
    return lower(x) + Q(1,10**6)


best=1
for i in range(55):
    a,b=Q(i,100),Q(i+1,100)
    # q in [a,b], d=q^2
    l=Q(157,100)*(lower(3*(1-3*b*b/4))-upper(1-a*a/4))-Q(28,25)*b**3
    m=lower(2-b*b)
    D=2*m/3+(Q(2,3)-Q(28,25))*b
    D+=Q(2,5)*a*(m+3*a/4)**2+Q(32,105)*a*a*(m+3*a/4)**3
    e=Q(1,3)+b*b/15+b**4/70
    if l<=Q(2,3) or D<=0 or l*D<=3*e:
        raise ArithmeticError((a,b,l,D,e))
    best=min(best,l*D-3*e)
print("Minimum lower bound on excess, scaled by 10000 and floored",best*10000//1)
