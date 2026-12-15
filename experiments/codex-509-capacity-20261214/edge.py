"""Enclose the difference at the nearly radial corner, using directed endpoints."""
from fractions import Fraction as Q
from math import isqrt


def up(x, n=10**8):
    return Q(1 + isqrt(x*n*n // 1), n)


def check(n=256):
    m = Q(39, 100)
    best = -10
    for j in range(21):
        v, V = Q(j, 1000), Q(j+1, 1000)
        integral = 0
        for k in range(n):
            p, P = Q(k, n)**2, Q(k+1, n)**2
            q, Q1 = Q(n-k-1, n)**2, Q(n-k, n)**2
            g2 = p*p + q*q + 2*m*v*p*q
            G = up(P*P + Q1*Q1 + 2*V*P*Q1)
            value = -q/(q+V*P)*(q+2*m*v*p)/(G*(G+P))
            num = (2-(2+4*m*m)*v)*P-2*m*q
            if num > 0:
                value += up((Q1/(Q1+m*v*p))**3)*num/(2*g2)
            else:
                value += (q/(q+V*P))**2*num/(2*G*G)
            # Keep the sum on one integer grid, with upward rounding.
            integral -= (-value * 10**8) // 1
        best = max(best, Q(integral, n*10**8) + 2*up(V))
    print("Upper bound on the scaled difference", -((-best*10000)//1), "/ 10000")
    if best >= -Q(18, 1000):
        raise ArithmeticError("corner enclosure failed")


if __name__ == "__main__":
    check()
