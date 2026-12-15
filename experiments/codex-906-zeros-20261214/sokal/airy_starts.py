"""Rational sign brackets for the small Airy zeros and ancillary bounds."""
from fractions import Fraction as F
from math import factorial

CENTERS = [2338107410460,4087949444131,5520559828096,
           6786708090072,7944133587121,9022650853341]


def need(value):
    if not value:
        raise ArithmeticError("sign or enclosure failure")


def atan_inv(k,n):
    return sum(F((-1)**j,k**(2*j+1)*(2*j+1)) for j in range(n+1))


def gamma_third(j):
    # Gamma(j/3)=3 integral t^(j-1) exp(-t^3) dt. Cut at t=4.
    def partial(n):
        return sum(F(3 * 4**j * (-64)**k, factorial(k)*(3*k+j))
                   for k in range(n+1))
    return partial(251),partial(252)+F(1,10**26)


def series(x,a,m):
    # A + beta*x*B. Here a=0 gives A, a=1 gives B.
    total=term=F(1)
    for k in range(1,m+1):
        term *= -x**3 / (3*k*(3*k+2*a-1))
        total += term
    return total


def main():
    low_pi=16*atan_inv(5,15)-4*atan_inv(239,6)
    high_pi=16*atan_inv(5,16)-4*atan_inv(239,5)
    need(F('3.141592653589792') < low_pi < high_pi < F('3.141592653589794'))
    need(F(8,3)**64 > 10**26)
    g1,g2=gamma_third(1),gamma_third(2)
    need(0 < g1[0] < g1[1] < F(27,10))
    need(0 < g2[0] < g2[1])
    a=F('1.442249570307408382321638')
    b=a+F(1,10**24)
    need(a**3 < 3 < b**3)
    beta=(a*g2[0]/g1[1],b*g2[1]/g1[0])
    for j,m in enumerate(CENTERS,1):
        for direction in [-1,1]:
            x=F(m+100*direction,10**12)
            need(0 < x < 10)
            v2=F(4,9)*x**3
            t=F(4*j-1,4)
            need((high_pi*t-F(1,10))**2 < v2 < (low_pi*t+F(1,10))**2)
            ys=[series(x,0,k)+c*x*series(x,1,l)
                for k in [88,89] for l in [88,89] for c in beta]
            need(all((-1)**j*direction*y>0 for y in ys))
    print("Six Airy sign brackets and Gamma(1/3) < 2.7 verified")


if __name__=='__main__':
    main()
