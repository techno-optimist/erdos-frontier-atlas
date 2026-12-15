"""Replay diagnostics for constants.md and lines.md, standard Python only.

First compare rectangle transitions exactly. Then sample the actual factorial
series by high-precision recurrence and Newton iteration. The latter checks
are numerical diagnostics, not enclosures or parts of the proof.
"""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from math import pi, sqrt
from cmath import phase as arg


def require(test):
    if not test:
        raise ArithmeticError("failed row check")


def rectangles():
    count = skipped = 0
    for block in ((1,), (2,), (1, 2), (2, 3, 1, 2, 5), (1, 1, 4, 2)):
        digits = (1,) + block*13 + (3, 2)
        v = [(1, 0), (0, 1)]
        for a in digits:
            v.append(tuple(a*b+c for b,c in zip(v[-1], v[-2])))
        alpha = F(*v[-1])
        basis = [(q, q*alpha-p) for p,q in v]
        last = None
        for i in range(3, len(v)-2):
            q, e = basis[i]
            r, f = basis[i-1]
            a = digits[i-1]
            x = abs(basis[i+1][1]/e)
            y = F(r, q)
            corners = []
            for m in range(a+1):
                s, g = r+m*q, f+m*e
                require(abs(q*g-s*e)==1 and e*g < 0)
                t = -q*s/(e*g)  # 4*pi^2 Q^4 at perpendicularity
                h = (m+y)*(a+x-m)
                require((s*s+t*g*g)/(q*q+t*e*e)==h)
                corners.append((t, (1+h)**2/h, s, g))
            if last is not None:
                require(last == corners[0][:2])
            last = corners[-1][:2]
            skipped += max(a[1] for a in corners) > max(corners[0][1], corners[-1][1])
            for (t,l,s,g), (T,L,S,G) in zip(corners,corners[1:]):
                require(t < T)
                for j in range(5):
                    z = t+(T-t)*j/4
                    r = (q*q+z*e*e)*(s*s+z*g*g)*(S*S+z*G*G)
                    value = r*r/z**3
                    require(value <= max(l,L))
                    if j == 0:
                        require(value == l)
                    if j == 4:
                        require(value == L)
                    count += 1
    require(skipped > 0)
    print(count, "circumradius checks,", skipped, "failures from omitting intermediate rectangles")


PI = D("3.1415926535897932384626433832795028841971693993751058209749")


def mul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def cis(t):
    t -= (t/(2*PI)).to_integral_value()*(2*PI)
    v, r = D(1), D(1)
    u, s = t, t
    for k in range(1, 46):
        v *= -t*t/((2*k-1)*(2*k))
        u *= -t*t/(2*k*(2*k+1))
        r += v
        s += u
    return r, s


def evaluate(coeff, w, M):
    value = slope = 0j
    for sign, a in zip((1, -1), coeff):
        y = (D(sign*w.real)/D(M)).exp()
        u, v = cis(D(sign*w.imag)/D(M))
        u *= y
        v *= y
        c = d = e = f = D(0)
        for g,h,j,k in a:
            c,d = c*u-d*v+g, c*v+d*u+h
            e,f = e*u-f*v+j, e*v+f*u+k
        # Preserve cancellation between the two halves before rounding.
        if sign == 1:
            vals = c,d,e,f
        else:
            a,b,j,k = vals
            value = complex(a+c,b+d)
            slope = complex(j+e,k+f)
    return value, slope/M


def row(q,a,p,n,x,B):
    A = 1-(1-1/p)*x/(x+n)
    G = abs(complex(A,B))
    M = q*G
    L = x/M**2
    Q = sqrt(x/A)
    # The cyclic phase and two Fourier coefficients at resonance.
    cyclic = [cis(PI*D(a*j*(j+q) % (2*q))/q) for j in range(q)]
    def fourier(l):
        return sum(complex(*mul(c, cis(2*PI*l*(x-j)/q))) for j,c in enumerate(cyclic))
    phase = arg(fourier(-1)/fourier(0))
    def ratio(j):
        r = D(x)/j
        z = D(n+j)/(n+x)
        if p == 2:
            r *= z.sqrt()
        if p == 4:
            r *= z.sqrt()*z.sqrt().sqrt()
        return r
    inc = cis(D(B)/x)
    u = cis(D(B)/(2*x))
    v = (D(1), D(0))
    a1 = a2 = D(1)
    pos, neg = [], []
    for k in range(1+int(24*Q)):
        if k:
            a1 *= ratio(x+k)
            if k <= x:
                a2 /= ratio(x-k+1)
            v = mul(v,u)
            u = mul(u,inc)
        for j,a,out in ((k, a1, pos), (-k, a2, neg)):
            if j < -x:
                continue
            r,s = mul(cyclic[(x+j)%q], v)
            if not j and out is neg:
                r,s = D(0),D(0)
            r,s = a*r,a*s
            out.append((r,s,j*r,j*s))
    coeff = pos[::-1], neg[::-1]
    normal = complex(B,A)/G
    def root(j):
        angle = (2*j+1)*pi+2*pi*pi*L*B-phase
        w = normal*(pi*A + 1j*angle/(2*pi*L))
        for _ in range(12):
            val, derivative = evaluate(coeff, w, M)
            step = val/derivative
            w -= step
            if abs(step) < 1e-11:
                return w
        raise ArithmeticError("Newton iteration failed")
    j = round((phase-2*pi*pi*L*B-pi)/(2*pi))
    roots = [root(k) for k in (j-1,j,j+1)]
    offset = max(abs((w/normal).real-pi*A) for w in roots)
    spacing = max(abs(abs(r-s)*L-1) for r,s in zip(roots, roots[1:]))
    tangent = max(abs((s-r)*L-1j*normal) for r,s in zip(roots, roots[1:]))
    wrong = max(abs((s-r)*L-1j*normal.conjugate()) for r,s in zip(roots, roots[1:]))
    print(f"p={p} n={n} q={q} x={x} B={B} D={L:.2f} "
          f"max row offset {offset:.5g}, max spacing error {spacing:.5g}, "
          f"tangent error {tangent:.5g}, reflected error {wrong:.5g}")
    require(offset < 0.3 and spacing < 0.06 and wrong > 2*tangent)


if __name__ == "__main__":
    rectangles()
    with localcontext() as ctx:
        ctx.prec = 52
        for params in ((43, 17, 1, 0, 7200, 0),
                       (73, 18, 2, 0, 4800, 0),
                       (29, 11, 4, 1800, 5300, 1),
                       (17, 7, 2, 0, 26000, -5),
                       (11, 4, 4, 90000, 78000, 16)):
            row(*params)
