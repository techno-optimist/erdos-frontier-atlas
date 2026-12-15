"""Integer and rational enclosures for the two-contact comparison in focal.md."""
from fractions import Fraction as Q
from math import isqrt


def check(condition):
    if not condition:
        raise ArithmeticError("failed bound")


def coefficients():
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
        dsum += d
        esum += e
    ratio = a/even/(1 - Q(1, 2*n0))
    check(ratio <= Q(77, 100))
    check(dsum + (1 - ratio)*c*(1 - Q(1, 4*n0 + 2))/4 >= Q(562, 10000))
    check(esum + c/2 <= Q(4608, 10000))
    check(esum + c/2 - Q(9,25)*ratio*c/4 >= Q(452,1000))
    check(dsum + (1-a/even)*c/4 <= Q(57,1000))


P = 10**8


def secant(z):
    if z < Q(9,50):
        return (z - Q(1,10))*Q(25,2)*secant(Q(9,50))
    return Q(22,7)*(z*Q(4608,10000) - Q(562,10000))


def vertical(m=1000, n=1024):
    # Integrate J_R from below and J_vertical from above.
    best = 10
    for j in range(m//5, 2*m):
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
        rhs = secant(Q(j+1,2*m)) if z < Q(1,5) else (Q(1,4) if z >= Q(1,2) else Q(0))
        slack = lhs - rhs
        if slack < best:
            best = slack
            worst = j
    print("vertical minimum scaled by 10000 and rounded down", int(best*10000//1), "at", worst)
    check(best > 0)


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
    check(best < 0)


if __name__ == "__main__":
    coefficients()
    vertical()
    horizontal()
    print("All checks passed.")
