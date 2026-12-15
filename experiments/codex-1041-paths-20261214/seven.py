"""Exact signs and rays for the limiting degree-seven pattern."""
from fractions import Fraction as F
from math import comb


def need(t):
    if not t:
        raise ArithmeticError("failed")


def remainder(p):
    a = p[:]
    for i in range(len(a)-1, 1, -1):
        a[i-1] -= a[i]
        a[i-2] -= F(417,40)*a[i]
    return a[:2]


h = [0,-F(23013813,32000), F(551827,800), -F(329507,1600),0,0,0,1]
D = [0,F(162,25),-F(9,5),-1]
der = [j*c for j,c in enumerate(h)][1:]
need(remainder(der)==[0,0])
need(remainder(h)==[-F(203624019,32000),0])
a,b = remainder(D)
need(a-b/2 == -F(41,80))
for l,r in [('-3.52','-3.51'),('.823','.824'),('1.80','1.81'),('1.88','1.89')]:
    def poly(x):
        return sum(c*F(x)**j for j,c in enumerate(der))
    need(poly(l)*poly(r)<0)
print("Degree seven, critical data verified")

for (x,y),target in [((1,3),[1100,3300,-1900,-180,5300,1900]),
                     ((-2,-1),[750,2000,460,-590,250,29])]:
    a,b = 1,0
    for j in range(1,8):
        a,b = a*x-b*y,a*y+b*x
        if j<2:
            continue
        low = sum(min(c*b*comb(k,j)*t**(k-j) for t in [F('.823'),F('.824')])
                  for k,c in enumerate(h) if k>=j)
        need(low>=target[j-2])
print("Degree seven, both rays verified")
