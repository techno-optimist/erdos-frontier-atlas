"""Rational trial checks for the pinned and independent nonbinary digits."""
from fractions import Fraction as Q
from functools import lru_cache


MU, THETA = Q(".05189292"), Q(".8842925")
HALF, THREE, SEVEN = Q(1, 2), Q(3, 2), Q(7, 2)
# a_1,...,a_e then trial c_0,...,c_e then trial d_0,...,d_{e-1}.
# Entries in units of 10^-5. Each row of c's sums to 100000.
TABLE = {
    2: ([33517, 17266],
        [41356, 35251, 23393],
        [7984, 3080]),
    3: ([51861, 23810, 32833],
        [30254, 28629, 26547, 14570],
        [8340, 3659, 3400]),
    4: ([40037, 19734, 27568, 21182],
        [23948, 22368, 23884, 19383, 10417],
        [5561, 2990, 3636, 1713]),
    5: ([44567, 18200, 33067, 23969, 23678],
        [19598, 18740, 19027, 19418, 15578, 7639],
        [4957, 2229, 3860, 2519, 1411]),
}


def check(ok):
    if not ok:
        raise ArithmeticError("failed nearest-neighbor check")


PREC = 10**20


@lru_cache(None)
def log_bounds(x):
    """Rational brackets via powers of two and the atanh series."""
    check(x > 0)
    z = Q(x)
    k = 0
    while z > 2:
        z /= 2
        k += 1
    while z < 1:
        z *= 2
        k -= 1
    y = (z-1)/(z+1)
    n = 24
    s = 2*sum(y**i/i for i in range(1, 2*n, 2))
    err = 2*y**(2*n+1)/((2*n+1)*(1-y*y))
    lo = Q(int(PREC*s), PREC)
    hi = Q(int(PREC*(s+err))+1, PREC)
    if k:
        a,b = log_bounds(2)
        lo += min(k*a,k*b)
        hi += max(k*a,k*b)
    return lo,hi


def lower(terms):
    return sum(min(w*a, w*b) for w,x in terms for a,b in [log_bounds(x)])


def scale(w, terms):
    return [(w*t,x) for t,x in terms]


def upper(terms):
    return -lower(scale(-1, terms))


def entropy(p):
    return [(-p,p), (p-1,1-p)] if p not in (0,1) else []


def tangent(r):
    """Terms for G(r)-r G'(r), G'(r), in that order."""
    check(0 < r < HALF)
    w = 1-HALF/(1-r)
    deriv = [(w,1-r), (-w,r)] + scale(-HALF/(1-r)**2,entropy(r))
    return scale(w,entropy(r))+scale(-r,deriv), deriv


def atoms(a,c,d):
    # Dictionary keys are (latent label, first digit, second digit).
    e = len(a)-1
    w = {}
    for j in range(e+1):
        w[j,j,j] = (1-a[j])*c[j] - (d[j] if j<e else 0)
        if j<e:
            w[j,j+1,j+1] = a[j+1]*c[j+1]-d[j]
            w[j,j+1,j] = w[j,j,j+1] = d[j]
    check(min(w.values())>0 and sum(w.values())==1)
    return w


def costs(e,w):
    # Build all marginal and conditional trial laws by direct grouping.
    def add(k,v):
        m[k] = m.get(k,0) + v
    m = {}
    for (j,x,u),v in w.items():
        a, t = min(x,u),abs(x-u)
        add(("r",a),v/2)
        add(("r",a+e-x),v/2)
        for key in (("v",t),("j",j),("uv",u,t),("xuv",x,u,t),
                    ("xd",x,a),("jxd",j,x,a),("xu",x,u)):
            add(key,v)
    out = {}
    for (j,x,u),v in w.items():
        a,t = min(x,u),abs(x-u)
        prod = (m["r",a]*m["r",a+e-x]*m["v",t]
                * m["xuv",x,u,t]/m["uv",u,t]
                * m["jxd",j,x,a]/m["xd",x,a]
                * v/m["xu",x,u])
        out[j,x,u] = [(-1,prod), (-THREE,m["j",j])]
    return out


def pinned(e):
    a,c,d = [[Q(v,100000) for v in row] for row in TABLE[e]]
    a.insert(0,Q(0))
    check(len(a)==len(c)==len(d)+1==e+1 and sum(c)==1)
    check(min(c)>0 and min(a[1:])>0 and max(a)<1)
    L = costs(e,atoms(a,c,d))
    candidates = []
    for j in range(e+1):
        base = L[j,j,j]
        if j<e:
            r = min(Q(".27"),d[j]/((1-a[j])*c[j]))
            intercept,slope = tangent(r)
            check(lower(intercept+slope)>Q(".01"))
            delta = (L[j,j,j+1]+L[j,j+1,j]+slope
                     +scale(-1,L[j,j,j]+L[j,j+1,j+1]))
            base = base + intercept
            # Since d_j <= (1-a_j)c_j, check both endpoints.
            choices = [base,base+delta]
        else:
            choices = [base]
        other = scale(a[j],L[j-1,j,j]) if j else []
        for z in choices:
            candidates.append(scale(1-a[j],z)+other+scale(-SEVEN,entropy(a[j])))
    return candidates


def independent(e):
    return [(3,e+1),(1,2),(Q(1,4),e)]


def margin(e, cost, mu=MU):
    return ([(SEVEN*THETA,e+1)] + scale(mu-1,cost)
            + scale(-mu,independent(e)))


def main():
    check(0<MU<1)
    for e in TABLE:
        least = min(lower(margin(e,t)) for t in pinned(e))
        check(least>Q(".001"))
        print("Exponent",e,"margin in millionths",int(least*10**6))
    # The two diagonal costs, at e = 6.
    e = 6
    p = Q(".046")
    r = (1+p)/2
    cost = [(-1,r*(1-r)/e),(-THREE,(1-p)/e)]
    last = [(-2,r),(-THREE,p)]
    check(lower(cost+scale(-1,last))>0)
    tail = lower(margin(e,cost))
    check(tail>Q(".02"))
    check(SEVEN*THETA > (1-MU)*Q(5,2)*Q(7,6)+MU*(3+Q(7,24)))
    print("Diagonal margin in millionths",int(tail*10**6))
    intercept,slope = tangent(Q(".3"))
    check(upper(intercept+slope)<0)
    check(min(upper(margin(2,t,Q(".1"))) for t in pinned(2))<0)
    print("Rejected a false supporting line and a perturbed mixture")


if __name__ == "__main__":
    main()
