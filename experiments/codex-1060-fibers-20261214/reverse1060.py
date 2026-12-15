"""Exact checks of both opposite-order estimates for #1060."""
from fractions import Fraction as F
from math import log


def local(odd,L,t,x,rho):
    eta=2*rho
    if not (0 <= eta <= F(1,5) and x**eta.denominator*L**eta.numerator>=1):
        raise ArithmeticError("charge")
    g=F(1)
    for d in range(2,42,2):
        if not odd or (d!=2 and d!=8):
            delta=t*t+t-1 if d==2 else t**d
            if delta<=0:
                raise ArithmeticError("nonpositive weight")
            g+=delta*L**(-d//2)*(x if d<=(6 if odd else 4) else 1)
        need=F(d)
        if rho:
            if odd:
                if d>=8:
                    need-=F(2,5)*(d-4)
            else:
                need-=F(11,20)*max(0,d-4)
        # Odd capacities use the identical g and one more unit of saving.
        if g**need.denominator>L**need.numerator:
            raise ArithmeticError((d,g,need))
        if d==40 and (1+t*t/(L-t*t))**need.denominator>L**need.numerator:
            raise ArithmeticError("tail")
    print("Odd" if odd else "General", "enhanced" if rho else "basic",
          "coefficient for display only",log(L)-log(t)/2)


def parity(odd,rho):
    for r in range(1,41):
        slack=F(r,2*r+2)
        if r%2:
            slack=F(1,2)
        if odd:
            slack+=sum(F(2,5)*(i-5) for i in range(8,r+1))/(F(r+1))
        else:
            slack+=sum(F(11,20)*max(0,i-i%2-4) for i in range(r+1))/(F(r+1))
        if slack<rho*r:
            raise ArithmeticError((r,slack,rho))


if __name__=='__main__':
    local(False,F(1083283,10**6),F(699146,10**6),F(1),F(0))
    local(True,F(11566001,10**7),F(1),F(1),F(0))
    for odd,rho in [(False,F(19,200)),(True,F(1,14))]:
        parity(odd,rho)
    local(False,F(108251,10**5),F(1399,2000),F(98505,10**5),F(19,200))
    local(True,F(4619,4000),F(1),F(979655,10**6),F(1,14))
