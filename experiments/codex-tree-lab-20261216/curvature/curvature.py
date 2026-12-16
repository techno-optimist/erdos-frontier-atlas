"""Erdős #993, S:triage:993. Certified limiting log-curvature, integer intervals only."""
from fractions import Fraction as Q
from decimal import Decimal
import json

S = 10**72
L, H = 16, 160  # Simpson interval length and reciprocal step
DEPTH = 50


def need(ok, why):
    if not ok:
        raise ArithmeticError(why)


class I:
    """Closed intervals with endpoints in S^{-1} Z."""

    __slots__ = 'l', 'u'

    def __init__(self, l, u=None):
        self.l = l
        self.u = l if u is None else u
        need(type(l) is int and type(self.u) is int and self.l <= self.u, 'bad bounds')

    @classmethod
    def val(cls, x):
        if isinstance(x, cls):
            return x
        x = Q(x) * S
        return cls(x.numerator // x.denominator, -(-x.numerator // x.denominator))

    def __neg__(self):
        return I(-self.u, -self.l)

    def __add__(self, other):
        other = self.val(other)
        return I(self.l + other.l, self.u + other.u)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-self.val(other))

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        if type(other) is int and other >= 0:
            return I(self.l * other, self.u * other)
        other = self.val(other)
        v = (self.l * other.l, self.l * other.u, self.u * other.l, self.u * other.u)
        return I(min(v) // S, -(-max(v) // S))

    __rmul__ = __mul__

    def reciprocal(self):
        need(self.l > 0, 'denominator')
        return I(S*S // self.u, -(-S*S // self.l))

    def __truediv__(self, other):
        return self * self.val(other).reciprocal()

    def __pow__(self, n):
        y = I.val(1)
        for _ in range(n):
            y = y * self
        return y

    def within(self, lo, hi):
        return I.val(lo).u < self.l and self.u < I.val(hi).l

    def show(self, digits=9):
        # Decimal rendering only. Proof checks never use it.
        d = 10**digits
        return [str(Decimal(x)/d) for x in (self.l*d//S, -(-self.u*d//S))]


def join(lam, *branches):
    """Occupation odds, mean, conditional mean difference, alpha, gain."""
    one = I.val(1) if isinstance(lam, I) else Q(1)
    r, mean, delta, alpha, gain = lam, 0, one, 0, 1
    for x, mu, gap, a, b in branches:
        r = r / (1+x)
        mean += mu
        delta -= gap*x/(1+x)
        alpha += a
        if b:
            gain = 0
    return r, mean + delta*r/(1+r), delta, alpha+gain, gain


def terminal(lam, d):
    v = join(lam)
    u = join(lam, v)
    if d == 2:
        for _ in range(6):
            u = join(lam, u)
        return u
    w = join(lam, v, join(lam, u, u))
    return join(lam, join(lam, u, w))


def ballast(lam):
    tree = join(lam)
    for k in [1, 6, 4, 3, 5, 4]:
        tree = join(lam, *([tree]*k))
    return tree


def gap(lam, d):
    r = terminal(lam, d)[0]
    return r*(1+r)**d - lam


def enclose(d):
    lo = Q(79 if d == 2 else 56)
    hi = lo + 1
    need(gap(lo,d) > 0 > gap(hi,d), 'no sign change')
    for _ in range(190):
        m = (lo + hi) / 2
        if gap(m,d) > 0:
            lo = m
        else:
            hi = m
    lam = I(I.val(lo).l, I.val(hi).u)
    need(gap(Q(lam.l, S),d) > 0 > gap(Q(lam.u, S),d), 'lost sign change')
    return lam


def square(z):
    a, b = z
    return (a*a - b*b, 2*(a*b))


def cube(z):
    a, b = z
    c, d = square(z)
    return (a*c - b*d, a*d + b*c)


def mix(p, x, y):
    return ((1-p)*x[0] + p*y[0], (1-p)*x[1] + p*y[1])


def initial(d, p, q, a):
    # Conditional variances of W0, W1.
    b = d*p*p
    v0 = p*(1-p) / (b - 1 + p - p/b)
    v1 = v0 / b
    need(v0.within(0, 1) and v1.within(0, 1), 'conditional variances')
    return (a**DEPTH).reciprocal(), (q*q + v0), ((1-q)*(1-q) + v1)


def transforms(t, p, q, init, power_d):
    power, m0, m1 = init
    u = t * power
    if DEPTH % 2:
        u = -u
    # E|Wi|^3 / 6 < 12, from the exponential moment bound.
    error = 12 * (max(abs(u.l), abs(u.u))**3 // (S*S) + 1)
    err = I(-error, error)
    half = (u*u) / 2
    X = (1 - m0*half + err, -q*u + err)
    Y = (1 - m1*half + err, (1-q)*u + err)
    for _ in range(DEPTH):
        X, Y = power_d(mix(p, X, Y)), power_d(X)
    return X, Y


def exp_bound(x):
    """Positive Taylor terms and geometric majorant after degree 10."""
    term = total = Q(1)
    for j in range(1,11):
        term *= x / j
        total += term
    return total + term * x / (11-x)


def curvature(d):
    need(d in (2, 3), 'arity')
    lam = enclose(d)
    r, mean, delta, alpha, gain = terminal(lam, d)
    p = r/(1+r)
    q = p/(1+p)
    a = d*p
    C = delta - I.val(1)/(1+a)
    need(not gain and alpha == 2*d, 'terminal independence')
    theta = (mean + (q-p)*delta + q/(d-1)) / (I.val(alpha) + I.val(d)/(d*d-1))
    if d == 2:
        need(a.within('1.57','1.58') and (d*p*p).within('1.23','1.24'), 'binary scale')
        need(C.within('-.305','-.304') and theta.within('.93455','.93456'), 'binary projection')
        need((a**20).l > 2**13*S, 'binary block exponent')
        seed_l, seed_u, bound = 4, 8, Q(1,8)
        recur, outer = square, cube
        b4, steps = 6000, 3
    else:
        need(a.within('2.01','2.02') and (d*p*p).within('1.34','1.35'), 'ternary scale')
        need(C.within('-.341','-.340') and theta.within('.94542','.94543'), 'ternary projection')
        need((a**100).l > 3**63*S, 'ternary block exponent')
        seed_l, seed_u, bound = 3, 7, Q(3,10)
        recur, outer = cube, lambda z: square(square(z))
        b4, steps = 12000, 2
    m = exp_bound(1 + Q(1,8)/(Q('0.23') if d == 2 else Q('0.34')))
    need(2*m < 12 and 48*m**(d+1) < b4, 'exponential moment')
    init = initial(d, p, q, a)
    sums = [I(0)]*3
    lip = I(0)
    for j in range(L*H+1):
        t = I.val(Q(j, H))
        X, Y = transforms(t, p, q, init, recur)
        if seed_l*H <= j <= seed_u*H:
            for x, y in (X, Y):
                need((x*x + y*y).u < S*(bound-Q(2,H))**2, 'tail seed')
        re, im = mix(q, outer(mix(p, X, Y)), outer(X))
        vals = [re, t*im, -t*t*re]
        wt = 1 if j in (0,L*H) else 4 if j % 2 else 2
        sums = [s + wt*v for s,v in zip(sums, vals)]
        if j < L*H:
            end = I.val(Q(j+1,H))
            # |M(t)| <= |Re|+|Im|+2/H over the next cell.
            u = max(max(abs(x.l),abs(x.u))+max(abs(y.l),abs(y.u)) for x,y in (X,Y))
            lip += (1+end**3)*(I(u)+I.val(2)/H)**(d+1)/H
    # The tail bound applies even with weights through t^3.
    need(seed_l*(a**steps).u < L*S and seed_l*a.u < seed_u*S, 'seed coverage')
    b = bound**((d+1)*d**steps)
    need(3**4*b < Q(1,2) and 2*(3*L)**4*b < Q(1,10**6), 'Fourier tail')
    need(lip.u < 64*S, 'Lipschitz bound')
    max4 = b4*(L**2 + 8*L + 12)
    need(Q(L*max4,180*H**4) < Q(1,1000), 'Simpson bound')
    errors = I(-S*1001//10**6, S*1001//10**6)
    f, g, h = [w/(3*H) + errors for w in sums]
    need(f.within('.53','.61') and g.within(0,'.013') and h.within('.002','.038'), 'signs')
    need((f*h-g*g).l*1200 > S, 'not strictly log-convex')
    out = {'arity':d,'activity':lam.show(), 'scale':a.show(), 'projection':C.show(),
           'rank_fraction':theta.show(), 'pi_f':[x.show() for x in (f,g,h)],
           'limit_positive_log_curvature':True}
    if d == 3:
        R, M, D, A, B = ballast(lam)
        need(A == 1701 and B == 1 and D.within(13,15) and M.within(1502,1503), 'ballast')
        need((M/(I.val(A)-I.val(1)/2)).u * 1000 < 884*S, 'ballast ratio')
        out['ballast_mean'] = M.show()
        out['ballast_ratio_upper'] = '0.884'
    return out


def verify():
    return {'surface':'S:triage:993', 'log_curvature':[curvature(d) for d in (2,3)],
            'all_trees_unimodality_checked':False}


if __name__ == '__main__':
    print(json.dumps(verify(), sort_keys=True))
