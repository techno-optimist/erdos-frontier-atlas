"""Exact small checks on strip.md, shift.md and the last cubic in fifteen.md."""

from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import comb, prod


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)


def columns(R, omit_cap=False):
    J = R//4+2
    for E in range(-R//2, 3*R):
        n = 0
        if E >= 0:
            for j in (0, 1):
                for k in range(2+(E % 2), (E+2*j)//3+1, 2):
                    if n < R:
                        yield (E+2*j-3*k)//2, j, k, 0
                        n += 1
        k = E % 2
        j0 = max(0, (3*k-E)//2)
        for j in range(j0, j0+R-n):
            i = j+(E-3*k)//2
            q = min(i//2, j)
            if not omit_cap:
                q = min(q, J+i-j+k)
            yield i, j, k, q


def sizes(R, omit_cap=False):
    J = R//4+2
    count = 0
    s = [0]*4
    for i, j, k, q in columns(R, omit_cap):
        check(min(i-2*q, j-q, k, q) >= 0 and (j < 2 or k < 2), "monomial")
        check(J+i-j+k-q >= 0, "uncleared denominator")
        check(2*(J+i-j+k-q)+k+2*q < 7*R//2+4, "strip degree")
        count += 1
        for idx, power in enumerate((i, j, k, q)):
            s[idx] += power
    check(2*count == 7*R*R, "column count")
    return s


def sample():
    R = 8
    J = R//4+2
    H, a, d, Y1 = 16, 5, 1, 1
    for Y, z in product([11, 21, 31], [16, 48]):
        y = Q(Y-Y1, a)
        check(y.denominator == 1 and (Y*Y-H*H) % a == 0, "residue")
        A = Q(d*(Y**2-H**2), a*(1-2*z))
        B = (z-1)/A
        l = Y/B
        check(d*B**2*l**2+a*A*(2*A*B+1) == d*H**2, "surface")
        for i, j, k, q in columns(R):
            left = (Y**2-H**2)**J*A**(i-2*q)*B**(j-q)*l**k*y**(2*q)
            exponent = i-j+k-q
            right = (Q(d, a*(1-2*z))**exponent
                     * Q(z-1)**(j-q-k)*(Y**2-H**2)**(J+exponent)
                     * Y**k*y**(2*q))
            check(left == right and right.denominator % 2, "shifted identity")
    print("Strip identity on six exact rational examples")


def local(omit=False):
    # H' = H and Y is simultaneously 3 mod 16, H mod 5 and -H mod 7.
    R, m, h, P = 8, 4, 8, 37
    J, H, a, Y0, mod = R//4+2, 1 << h, 35, 3, 1 << P
    Y1 = next(y for y in range(a) if (y-H) % 5 == 0 and (y+H) % 7 == 0)
    point = next(y for y in range(Y0, a*(1 << m), 1 << m) if (y-Y1) % a == 0)
    ni, nj = (P-1)//m+1, (P-1)//h+1
    def power(poly, exponent):
        y = [1]
        for _ in range(exponent):
            out = [0]*(len(y)+len(poly)-1)
            for i, j in product(range(len(y)), range(len(poly))):
                out[i+j] += y[i]*poly[j]
            y = out[:ni]
        return y
    def series(b, step):
        return [(-step)**i*(comb(b, i) if b >= 0 else
                           (-1)**i*comb(i-b-1, i)) for i in range(nj)]
    checks = 0
    for i, j, k, q in columns(R):
        e, f = i-j+k-q, j-q-k
        real = [power(p, n) for p, n in (
            ([Y0*Y0-H*H, 2*Y0, 1], J+e), ([Y0, 1], k), ([Y0-Y1, 1], 2*q))]
        invs = [series(-e, 2), series(f, 1)]
        constant = (-1 if f % 2 else 1)*pow(a, -e-2*q, mod)
        for w, v in product((-1, 0, 1), (1, 3, 9)):
            Y = point+(w*a << m)
            z = H*v
            A = (Y*Y-H*H)*pow(a*(1-2*z), -1, mod) % mod
            B = (z-1)*pow(A, -1, mod) % mod
            l = Y*pow(B, -1, mod) % mod
            expected = (pow(Y*Y-H*H, J, mod)*pow(A, i-2*q, mod)
                        *pow(B, j-q, mod)*pow(l, k, mod)*pow((Y-Y1)//a, 2*q, mod))
            actual = constant
            for poly, y in zip(real+invs, [Y-Y0]*3+[z]*2):
                actual *= sum(c*pow(y, t, mod) for t, c in enumerate(poly)
                              if not omit or t == 0)
            check((actual-expected) % mod == 0, "local expansion")
            checks += 1
    print("Shifted local evaluations modulo", mod, "checked", checks)


def schedules():
    n = Q(7, 2)
    check(n*n*(1-n*Q(".115")/12)/2 > Q("5.91"), "index margin")
    for shift in (False, True):
        for direct in (False, True):
            if shift:
                x, u = (Q(".2215"), Q(".114")) if direct else (Q(".2112"), Q(".1073"))
                a, t = Q(1141, 480), Q(91, 240)
                limit = Q(".22086" if direct else ".21060")
                goal = Q(2, 11) if direct else Q(15, 86)
            else:
                x, u = (Q(".22375"), Q(".105")) if direct else (Q(".2133"), Q(".0992"))
                a, t = Q(31, 16), Q(0)
                limit = Q(".22314" if direct else ".21292")
                goal = Q(28, 153) if direct else Q(16, 91)
            d = 5 if direct else 6
            # Signs for both affine branches of the exponent.
            check(1-a/Q("5.9")-Q(2, d) > 0, "u slope")
            check(-Q(13, 8)/Q("5.9")+Q(1, d) < 0, "x slope")
            check(-2+t/Q("5.9") < 0, "valuation slope")
            for xx, uu in ((Q(1, 5), 0), (Q(1, 5), Q(1, 5)), (Q(1, 3), 0)):
                for tau in (0, Q(uu)/2):
                    check(Q(".19") < 1-Q(13, 8)*xx-a*uu+t*tau <= Q(".675"),
                          "box corners")
            r = (1-Q(13, 8)*x-a*u)/Q("5.9")
            exp = u+r+max(x, 1-3*x-2*u)/d
            check(exp < limit < x-Q(".00002") and x/(1+x) < goal, "class cost")
            if direct:
                check(u == 1-4*x, "direct cutoff")
            else:
                rho = x-Q(".0001")
                det = [36-96*x-36*u-i*(1+x)-rho*(66-12*i+i*i) for i in range(7)]
                check(det.index(max(det)) == 3, "active minor")
                check(max(det) == Q("-.0045" if shift else "-.0027"), "minor margin")
                check(1-3*x-2*u < rho and 1-3*x-rho < min(rho, 4*x/5), "line")
            print("shift", shift, "direct", direct, "class cost", exp, "power", x/(1+x))


def cubic():
    # Derive all four rows from the two specialized multisets.
    def second(z):
        return z[0]*z[1]+z[1]*z[2]+z[2]*z[0]
    count = 0
    for X, Y in product(combinations_with_replacement((-1, 0, 1), 3),
                        combinations_with_replacement((-1, 1), 3)):
        b = 1-sum(X)
        if b != 2-sum(Y):
            continue
        c = 1-b
        e = 2*(second(X)-second(Y)+c)
        d = second(X)-c-e
        g = 2*(b-1)+c-d
        r = Y[1]
        check(-prod(X)-g+r**3+b*r*r+(d+e)*r == 0, "cubic survives")
        count += 1
    check(count == 4, "multiset count")
    print("All four cubic coefficient contradictions")


if __name__ == "__main__":
    schedules()
    cubic()
    sample()
    local()
    try:
        local(omit=True)
    except ArithmeticError as err:
        check(str(err) == "local expansion", "wrong local rejection")
        print("Rejected omitted positive-weight terms")
    else:
        raise ArithmeticError("missing local terms survived")
    # Third differences on four grids. The proofs of the leading terms are analytic.
    samples = [sizes(R) for R in (60, 120, 180, 240)]
    coeff = [Q(d-3*c+3*b-a, 6*60**3) for a, b, c, d in zip(*samples)]
    check(coeff == [Q(9, 4), Q(13, 16), Q(1, 2), Q(211, 480)], "grid coefficients")
    print("Strip coefficients", *coeff)
    try:
        sizes(60, omit_cap=True)
    except ArithmeticError as err:
        check(str(err) == "uncleared denominator", "wrong rejection")
        print("Rejected omitted denominator cap")
    else:
        raise ArithmeticError("omitted cap survived")
