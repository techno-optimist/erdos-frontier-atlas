"""Integer and rational enclosures for the two-contact comparison in twin.md."""
from fractions import Fraction as Q
from math import isqrt


def check(condition):
    if not condition:
        raise ArithmeticError("failed bound")


def coefficients(limit,D,E):
    n0 = 50
    a = b = c = Q(1)
    dsum = esum = 0
    for n in range(1, n0 + 1):
        a *= Q(4*n - 3, 4*n)**2
        b *= Q(4*n - 5, 4*n)**2
        odd = c/(4*n - 2)
        c -= odd
        even = c/(4*n)
        c -= even
        d, e = (even - a)/2, (odd + even - b)/2
        check(0 < e/10 <= d <= 9*e/50)
        if n == 5:
            check(a/even > Q(7,10))
        dsum += d*limit**(2*n-2)
        esum += e*limit**(2*n-2)
    ratio = a/even/(1 - Q(1, 2*n0))
    check(Q(7,10) < ratio < Q(77,100))
    if limit == 1:
        dsum += (1-ratio)*c*(1-Q(1,4*n0+2))/4
    check(dsum >= D)
    check(esum+c/2*limit**(2*n0)<=E)


P = 10**8


def secant(z,D,E):
    if z < Q(9,50):
        return (z - Q(1,10))*Q(25,2)*secant(Q(9,50),D,E)
    return Q(22,7)*(z*E - D)


def vertical(limit,D,E,end,margin,m=1000, n=1024):
    coefficients(limit,D,E)
    # Integrate J_R from below and J_vertical from above.
    best = 10
    for j in range(m//5, end):
        total = 0
        p = 4*m*m - j*j
        for k in range(n):
            total += 2*P*(m-j-1)*n*n//((j+1)*n*n+(m-j-1)*(k+1)**2)
            a = p*(k+1)**2-j*j*n*n
            b = k if a >= 0 else k+1
            total += -2*P*a*n*n//(j*j*n**4+p*b**4)
        check(total > 0)
        lhs = Q(total*isqrt(j*P*P//m),n*P*P)
        z = Q(j,2*m)
        rhs = secant(Q(j+1,2*m),D,E)
        slack = lhs - min(limit**2,(1/z-1)**2)*max(0,rhs)
        if slack < best:
            best = slack
            worst = j
    print("vertical minimum scaled by 10000 and rounded down", int(best*10000//1), "at", worst)
    check(best > margin)


def horizontal(m=50, n=128):
    best = -10000
    for j in range(m):
        total = 0
        a, b = Q(j,m), Q(j+1,m)
        for k in range(n):
            p0, p = Q(k,n)**2, Q(k+1,n)**2
            q0, q = Q(n-k-1,n)**2, Q(n-k,n)**2
            d0, d = p0**2+q0**2, p**2+q**2
            upper = -1/(4*(2*p+q)) + (5*p-6*q0)/(8*(d0 if 5*p>6*q0 else d))
            upper += b/(q0+b*(p0+q0)) - a*p0**2/(2*(q+a*p)*d)
            if upper > 0:
                w = Q(1) if not a else Q(1+isqrt(P*P*q//(q+a*p0)),P)
            else:
                w = q0/(q0+b*p)
            total += upper*w
        best = max(best, total/n)
    print("horizontal maximum scaled by 10000 and rounded up", -int(-best*10000//1))
    check(best < -Q(16,1000))


if __name__ == "__main__":
    vertical(Q(1), Q(562,10000), Q(4608,10000), 400, Q(9,1000))
    vertical(Q(24,25), Q(463,10000), Q(384,1000), 2000, Q(24,1000))
    horizontal()
    print("All checks passed.")
