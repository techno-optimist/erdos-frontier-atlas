"""Independent arithmetic audit of the P699 determinant drafts. Python 3.9+.

Run: python3 -IB check.py.  Uses only exact integer and rational arithmetic.
No source imports, file reads, external packages, or cached numerical tables.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def equal(actual, expected, label):
    require(actual == expected, f"{label}: {actual} != {expected}")


def reject(test, label, expected):
    try:
        test()
    except AssertionError as error:
        require(expected in str(error), f"{label} failed for an unrelated reason: {error}")
        print("REJECTED", label, "-", error)
        return
    raise AssertionError(f"negative control passed: {label}")


def c2(n):
    return comb(n, 2)


def root_coefficients():
    out = [F(1)]
    for i in range(7):
        out.append(out[-1] * (F(1, 3) - i) / (i + 1))
    equal(out[3:6], [F(5, 81), -F(10, 243), F(22, 729)], "cube-root coefficients")
    equal(out[4]**2 - out[3]*out[5], -F(10, 59049), "Cramer determinant")


def interpolation_and_pairs():
    # Orders in H,a,V,S. Substitute S up to H/(a^2 V^3).
    z = (F(2, 3), -F(1, 3), F(0), F(1, 3))
    e = (0, -1, -2, 0)
    ell = (*z[:3], z[3]-4)
    def upper(v):
        h, a, v0, s = v
        require(s > 0, "dyadic S exponent")
        return h+s, a-2*s, v0-3*s
    ratio = upper(tuple(x-y for x, y in zip(e, ell)))
    equal(ratio, (3, -8, -13), "E/lambda4")
    cost = tuple(x/c2(5) + int(i == 3) for i, x in enumerate(ell))
    equal(cost, (F(1, 15), -F(1, 30), 0, F(19, 30)), "S L^(1/10)")
    require(cost[0]+cost[1]/2 > 0, "absorb constant for a <= sqrt(27H)")
    h, a, v = upper(cost)
    equal((h, a, v), (F(7, 10), -F(13, 10), -F(19, 10)), "summed interpolation")
    cutoff = h/(1-v)
    equal(cutoff, F(7, 29), "old H cutoff")
    equal(ratio[0]+cutoff*ratio[2], -F(4, 29), "old interpolation slack")
    equal(64*ratio[0]+15*ratio[2], -3, "new interpolation slack")
    equal(-3+2*ratio[1]+(64-3*15-2*2), -4, "fifth difference for a > Y^2")
    agree = F(1, 2)+F(1, 3)
    loss = (1-F(1, 2))+(1-F(1, 3))
    equal((agree, loss), (F(5, 6), F(7, 6)), "agreement coefficients")
    for alpha, theta in [(F(1, 4), F(1, 5)), (cutoff, F(7, 36)), (F(15, 64), F(15, 79))]:
        split = 1/(1+alpha)
        equal((alpha*split, 1-split), (theta, theta), "geometric progression split")
        delta = (theta+1-agree)/2
        require(1-agree < delta < theta, "pairs need a positive epsilon window")
    print("PASS interpolation, geometric splits, pair agreement")


def minor_orders(b):
    # Four-degree polynomial block plus b columns of A-degree one.
    n = 5+b
    scale_s = sum(range(5))+sum(range(b))
    return scale_s, [c2(n-i)+c2(i) for i in range(b+1)]


def global_sums():
    power, orders = minor_orders(3)
    equal((power, orders), (13, [28, 21, 16, 13]), "global minor orders")
    # Every tuple gives exponents in Y,D,a,tau with tau=S/S_*.
    s = (64-3*15, -3, -2, 1)
    z = tuple((u+v)*F(1, 3) for u, v in zip(s, (128, 0, -1, 0)))
    e = (-30, -2, -1, 0)
    equal(z, (49, -1, -1, F(1, 3)), "Z scale")
    terms = []
    for i, d in enumerate(orders):
        powers = tuple(power*u+(3-i)*v+i*w for u, v, w in zip(s,z,e))
        equal(powers, (394-79*i, -42-i, -29, 14-F(i, 3)), "T delta^i")
        y, dy, a, tau = (x*F(1, d) for x in powers)
        require(dy < 0 and a < -1 and tau > 0, "summability in D,a,tau")
        terms.append(y)
        if i == 1:
            equal((-dy, -a-1, tau), (F(43, 21), F(8, 21), F(41, 63)), "critical tails")
            tail = min(-dy, -a-1, tau)
    equal(terms, [F(394, 28), 15, F(236, 16), F(157, 13)], "Y powers")
    eta = F(1, 10000)
    eps = eta/4
    require(eps < eta*tail and max(terms[:1]+terms[2:])+eps < 15, "epsilon absorption")
    equal(z[0]/4+2*(1+z[2]/4), F(55, 4), "quartic overlay")
    equal(s[0]-F("4.01"), F("14.99"), "critical overlay")
    # Constants 27,3,9 change the exponents by <= eta once Y >= 27^10000.
    for powers, center in [(s, 19), (z, 49), (e, -30)]:
        for d, a, u, c in product((0, eta), (0, eta), (-eta, 0), (0, eta)):
            value = sum(x*y for x,y in zip(powers,(1,d,a,u)))+c
            require(abs(value-center) < F("0.001"), "critical box containment")
    # Quartic evaluation on a small interval, r need only exceed 57 log2(Y)+O(1).
    for r in (1, 2, 3, 100):
        js = sum(j for j in range(r+1) for _ in range(4))
        equal(js, 2*r*(r+1), "quartic leading power")
        equal(c2(4*(r+1))-4*js, 6*(r+1), "quartic remaining width power")
        require(-2*58+6*19 < 0, "quartic exponential decay")
    print("PASS global determinant powers", *terms, "minimum critical tail gain", eta*tail)


W = F("4.01")
BOX = tuple(product((F("18.999"), F("19.001")),
                    (F("48.999"), F("49.001")),
                    (F("-30.001"), F("-29.999"))))
lam = lambda k: [f-k*s for s,f,e in BOX]


def local_initial():
    u = F("2.699")
    equal((min(lam(4)), max(lam(4))), (F("-27.005"), F("-26.995")), "lambda4")
    require(max(e for s,f,e in BOX) < min(lam(4)), "fourth difference from unspaced integers")
    equal(-max(lam(4))-10*u, F("0.005"), "spacing slack")
    equal(c2(12)*W+12*max(lam(4)), F("-59.28"), "local quartic")
    linear = max(e for s,f,e in BOX)-5*u-min(lam(4))
    equal(linear, F("-16.489"), "linear error")
    require(max(linear, -min(s for s,f,e in BOX)) < -16, "linear Q coefficient")


def seven_columns(u):
    power, orders = minor_orders(2)
    equal((power, orders), (11, [21, 15, 11]), "seven-column orders")
    # First check the true maxima, then the slightly looser independent bounds.
    vals = [max(power*s+2*f+(u-s)*d+i*(e-f) for s,f,e in BOX) for i,d in enumerate(orders)]
    require(max(vals) < 0, f"seven-column exponent {max(vals)}")
    base = max(power*s+2*f for s,f,e in BOX)
    edge = max(u-s for s,f,e in BOX)
    error = max(e-f for s,f,e in BOX)
    loose = [base+d*edge+i*error for i,d in enumerate(orders)]
    require(max(loose) < 0, "seven-column independent bounds")
    return loose


def quadratic(u):
    for k in (3,4,5):
        require(max(e-k*u for s,f,e in BOX) < min(lam(k)), f"rounding at order {k}")
    L = F("6.15")
    # q1 error scales as E S^5 / (F U^6). Use coupled extrema for controls.
    worst = max(e+5*s-f-6*u for s,f,e in BOX)
    require(worst < -L, f"quadratic q1 exponent {worst} fails at L={L}")
    err = max(e-6*u for s,f,e in BOX)
    q1 = max(lam(3))+err-2*min(lam(4))
    q2 = err-min(lam(4))
    require(W < L < min(s for s,f,e in BOX), "W << L << S")
    require(q1 < -L and q2 < -2*L, "quadratic Q coefficient bounds")
    return q1, q2


def columns(b, r):
    return [(i, 0) for i in range(3*r+b)] + [(i, j) for j in range(1, r+1) for i in range(b)]


def local_determinant(b, L):
    r = 100
    cols = columns(b,r)
    n = len(cols)
    equal(n, (3+b)*r+b, "rational column count")
    require(max(i+(r-j)*b+j*max(4,3+b) for i,j in cols) <= n-1, "degree after clearing")
    require(max(i+3*j for i,j in cols) == 3*r+b-1 and 4 <= b+3, "translation weight")
    i_sum = sum(i for i,j in cols)
    j_sum = sum(j for i,j in cols)
    equal((i_sum, j_sum), (c2(3*r+b)+r*c2(b), b*c2(r+1)), "column weights")
    exponent = (W-L)*c2(n)+L*i_sum+(max(lam(4))+4*L)*j_sum
    require(exponent < 0, "determinant does not decay")
    return exponent


def local():
    local_initial()
    u = F("3.70")
    seven = seven_columns(u)
    equal(seven, list(map(F, ["-14.266","-1.47","-19.272"])), "seven-column exponents")
    q1,q2 = quadratic(u)
    equal((q1,q2), (F("-6.185"), F("-25.194")), "quadratic Cramer bounds")
    equal((u+(q1+F("6.15"))/6,u-seven[1]/15),(F(4433,1200),F("3.798")),
          "conservative spacing window")
    results = [local_determinant(1,F(16)),local_determinant(2,F("6.15"))]
    equal(results, [F("-52322.75"),F("-13157.99")], "rational determinant exponents")
    print("PASS critical spacing and Cramer bounds, rational determinant exponents", *results)
    reject(lambda: seven_columns(F("3.80")), "overwide spacing 3.80", "exponent 3/500")
    reject(lambda: quadratic(F("3.69")), "underspaced quadratic step 3.69", "exponent -6133/1000")


# Polynomials are tuples of coefficients in increasing degree.
def add(p, q):
    n = max(len(p), len(q))
    return tuple(x+y for x,y in zip(p+(0,)*(n-len(p)), q+(0,)*(n-len(q))))


def mul(*ps):
    out = (F(1),)
    for p in ps:
        v = [0]*(len(out)+len(p)-1)
        for i,x in enumerate(out):
            for j,y in enumerate(p):
                v[i+j] += x*y
        out = tuple(v)
    return out


def value(p, x):
    return sum(k*x**i for i,k in enumerate(p))


def dd(xs, values):
    return sum(values[x]/prod(x-y for y in xs if y != x) for x in xs)


def determinant(rows):
    a = [list(map(F, row)) for row in rows]
    n = len(a)
    result = F(1)
    for j in range(n):
        piv = next((k for k in range(j,n) if a[k][j]), None)
        if piv is None:
            return F(0)
        if piv != j:
            a[j],a[piv] = a[piv],a[j]
            result = -result
        result *= a[j][j]
        for k in range(j+1,n):
            if a[k][j]:
                ratio = a[k][j]/a[j][j]
                for h in range(j,n):
                    a[k][h] -= ratio*a[j][h]
    return result


def graph(b, r, common=False, drop_slope=False):
    p = (2,-3,5,7,-9)
    q = (3,2) if b == 1 else (5,2,3)
    if common:
        p = mul(q, (1,4,5))
    xs = [2+i+i*i for i in range(7)]
    x0 = xs[0]
    qa = {x:F(value(p,x),value(q,x)) for x in xs}
    qv = {x:F(value(q,x)) for x in xs}
    q0, q1 = qv[x0], dd(xs[:2],qv)
    for k in range(5,6+(b==2)):
        adj = (q[1] if b==1 else q1)*dd(xs[1:k+1],qa)
        if b == 2:
            adj += q[2]*dd(xs[2:k+1],qa)
        equal(q0*dd(xs[:k+1],qa)+adj,0,"QA divided differences")
    C = (F(0),)
    for i in range(4):
        C = add(C, mul((dd(xs[:i+1],qa),), *((-x,1) for x in xs[:i])))
    residual = add(p,mul((-1,),q,C))
    c4 = qv[xs[4]]*dd(xs[:5],qa)
    c5 = qv[xs[5]]*dd(xs[:6],qa)
    if not drop_slope:
        c5 += dd(xs[4:6],qv)*dd(xs[:5],qa)
    if b == 1:
        equal(c5,0,"linear denominator c5")
    rebuilt = mul(*[(-x,1) for x in xs[:4]], (c4-xs[4]*c5,c5))
    require(add(residual,(0,)*6) == rebuilt, "residual polynomial coefficient mismatch")
    cols = columns(b,r)
    def matrix(numerator, anchor):
        rows = []
        for i,j in cols:
            row = mul(*([(-anchor,1)]*i + [numerator]*j + [q]*(r-j)))
            require(len(row) <= len(cols), "translated degree")
            rows.append(row+(0,)*(len(cols)-len(row)))
        return rows
    original = determinant(matrix(p,0))
    require(original, "singular cleared coefficient matrix")
    equal(determinant(matrix(residual,x0)),original,"cubic translation preserves determinant")


def identities():
    # After eliminating av^2 and Hv, compare coefficient vectors in B.
    # Both sides have degree <= 2 in A and <= 1 in s, so this grid suffices.
    for A,s in product((1,2,3),(1,2)):
        lhs = add(mul((A*A,), (3,0,s)), mul((-s,), (1,A), (1,A)))
        equal(lhs, (3*A*A-s,-2*A*s,0), "complementary identity")
    for b,r in product((1,2),(1,2,3,4)):
        graph(b,r)
    reject(lambda: graph(2,3,common=True), "uncancelled common denominator", "singular")
    reject(lambda: graph(2,3,drop_slope=True), "missing Q slope in c5", "coefficient mismatch")
    quartic = (7,-3,4,2,F(-5,7))
    xs = list(range(-6,6))
    matrix = [[x**i * value(quartic,x)**j for j in range(3) for i in range(4)] for x in xs]
    vand = prod(x-y for x in xs for y in xs if y<x)
    equal(determinant(matrix),quartic[4]**12*vand,"quartic determinant")
    print("PASS divided differences, polynomial reconstruction and translation, quartic identity")


if __name__ == "__main__":
    root_coefficients()
    interpolation_and_pairs()
    global_sums()
    local()
    identities()
    print("PASS all checks, including four expected rejections")
