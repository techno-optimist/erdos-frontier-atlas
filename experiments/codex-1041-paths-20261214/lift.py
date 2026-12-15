"""Rational interval check of the cubic coefficient in the degree lift."""
from fractions import Fraction as F
from itertools import permutations
from math import prod


def require(condition):
    if not condition:
        raise ArithmeticError('inequality failed')


class Interval:
    def __init__(self, lo, hi=None):
        self.a = F(lo)
        self.b = F(lo if hi is None else hi)
        require(self.a <= self.b)

    def __add__(self, x):
        x = interval(x)
        return Interval(self.a + x.a, self.b + x.b)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.b, -self.a)

    def __sub__(self, x):
        return self + (-x)

    def __rsub__(self, x):
        return -self + x

    def __mul__(self, x):
        x = interval(x)
        v = [u*w for u in (self.a, self.b) for w in (x.a, x.b)]
        return Interval(min(v), max(v))

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = interval(x)
        require(x.a*x.b > 0)
        return self * Interval(1/x.b, 1/x.a)

    def inside(self, a, b):
        require(F(a) < self.a and self.b < F(b))


def interval(x):
    return x if isinstance(x, Interval) else Interval(x)


class Complex:
    def __init__(self, x, y=0):
        self.x = interval(x)
        self.y = interval(y)

    def conj(self):
        return Complex(self.x, -self.y)

    def __neg__(self):
        return Complex(-self.x, -self.y)

    def __add__(self, z):
        if not isinstance(z, Complex):
            z = Complex(z)
        return Complex(self.x + z.x, self.y + z.y)

    def __sub__(self, z):
        return self + (-z)

    def __mul__(self, z):
        if not isinstance(z, Complex):
            z = Complex(z)
        return Complex(self.x*z.x-self.y*z.y, self.x*z.y+self.y*z.x)

    def __truediv__(self, z):
        w = self*z.conj()
        d = z.x*z.x+z.y*z.y
        return Complex(w.x/d, w.y/d)


def det(M):
    value = Interval(0)
    for p in permutations(range(4)):
        parity = sum(p[j] > p[k] for j in range(4) for k in range(j+1,4))
        value += (-1)**parity * prod(M[j][p[j]] for j in range(4))
    return value


def solve(M, rhs):
    den = det(M)
    den.inside('0.476', '0.477')
    return [det([[rhs[j] if k == col else M[j][k] for k in range(4)]
                 for j in range(4)]) / den for col in range(4)]


def box(s, scale=13):
    c, h = F(s), F(1,10**scale)
    return Interval(c-h, c+h)


def rows(vectors):
    return [[z.x for z in row] for row in vectors]+[[z.y for z in vectors[-1]]]


u, v = box('1.73205080756888'), box('2.23606797749979')
require(u.a**2 < 3 < u.b**2 and v.a**2 < 5 < v.b**2)
T = [Complex((1+u)/2), Complex((1-u)/2), Complex(F(-1,2),v/2)]
H = [box(s,11) for s in ('0.8122582841621','1.95430577061545','0.87358046473630')]
for t,h in zip(T,H):
    d = t.x*t.x+t.y*t.y
    require(h.a**3*d.b < 1 < h.b**3*d.a)

matrix = rows([[-t.conj()*h,t,t.conj()*t.conj()*h,-t*t] for t,h in zip(T,H)])
p,q,r,s = solve(matrix,[-1,-1,-1,0])
p.inside('-9.058','-9.057')
q.inside('-9.805','-9.804')
r.inside('11.254','11.255')
s.inside('7.885','7.886')
rhs = []
for t,h in zip(T,H):
    L = t*(4*q)+1-t*t*(7*s)
    M = -t*(5*r)+2*p
    N = -t*t*t*20+10
    rhs.append([-M*M/(N*t*18)+(L*L/(N*t*18)).conj()*h])
second = solve(matrix, [row[0] for row in rows(rhs)])
b = second[0]
b.inside('-55.233','-55.232')
g = F(-15,4)
coefficient = (8*p*p*p-12*q-20/g)/(54*g*g)+2*b/(3*g)
coefficient.inside('2.152','2.153')
print('PASS  2.152 < cubic coefficient < 2.153')
