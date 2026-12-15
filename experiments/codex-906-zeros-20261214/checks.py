"""Finite examples for growth schedules. Run under Python 3.9+, no packages.

The rational tests check the finite discrete identities, not the infinite
sufficiency proof. The spiral diagnostic uses floating point.
"""
from fractions import Fraction as F
from math import factorial, sqrt, pi, ceil
import cmath


def need(condition, message):
    if not condition:
        raise ArithmeticError(message)


def rejected(fn, message):
    try:
        fn()
    except ArithmeticError:
        return
    raise ArithmeticError("missed control: " + message)


def variance_test():
    # B_j = sum a_{j+i} R^i/i!, arbitrary finite nonnegative coefficients.
    cases = 0
    for a in ([1, 0, 3, 2, 0, 0, 81, 712], [0] * 13 + [7],
              [1 + (j * 593) % 257 for j in range(37)]):
        for r in (F(1, 7), F(7, 4), F(19)):
            dist = [[F(x) * r**i / factorial(i) for i, x in enumerate(a[j:])]
                    for j in range(len(a))]
            u = [sum(q) / sum(p) for p, q in zip(dist, dist[1:])] + [F(0)]
            for n, p in enumerate(dist[:-1]):
                mean = sum(i * t for i, t in enumerate(p)) / sum(p)
                var = sum((i - mean)**2 * t for i, t in enumerate(p)) / sum(p)
                need(mean == r * u[n], "mean")
                need(var == mean * (1 + r * (u[n+1] - u[n])), "variance")
                need(u[n+1] - u[n] >= -1 / r, "fall limit")
                if not var:
                    need(u[n+1] - u[n] == -1 / r, "monomial equality")
                cases += 1
    print("Rational moment checks", cases)


def binomial_test():
    # A high jump, a long decline, rapid small changes, then a high jump.
    V = [8, 5, 10, 6, 3, 2, 5, 1, 9, 3, 1, 14, 1, 4, 20,
         23, 7, 11, 33, 3, 1, 4, 5, 3, 11, 67] + [2] * 65 + [49, 7, 1]
    U = [max(m + V[m] for m in range(i+1)) for i in range(len(V))]
    T = [U[0]]
    for i, x in enumerate(U[1:], 1):
        T.append(x if x-i >= 2*(T[-1]-i) else T[-1])
    counts = 0
    for n in range(len(V)):
        a = [1]
        for j, t in enumerate(T[n:]):
            a.append(a[-1]*(t-n-j))
        profiles = {}
        for j, t in enumerate(T[n:]):
            d = t-n
            if d not in profiles:
                v = [1]
                for k in range(len(a)-1):
                    v.append(v[-1]*max(0, d-k))
                profiles[d] = [F(x*a[j], v[j]) for x in v]
        for j, value in enumerate(a):
            need(max(v[j] for v in profiles.values()) == value, "binomial support")
            if j < len(a)-1:
                need(profiles[T[n+j]-n][j] == value, "assigned line")
            counts += 1
    print("Binomial envelope entries", counts)


def terms(V, P, start, x, scale, direct=False):
    # Numerator and denominator of each product in (2) at r=x/scale.
    num = den = 1
    last = 0
    for i, v in enumerate(V):
        last = max(x*P*v, last-scale)
        if i < start:
            continue
        if direct:
            w = max(x*P*V[m]-(i-m)*scale for m in range(i+1))
        else:
            w = last
        num *= w
        den *= scale*P*(i+1)
        yield i+1, num, den


def build(V, P, scale):
    blocks, j = [], 0
    while j < len(V):
        lo, hi = 0, (len(V)+1)*scale
        while hi-lo > 1:
            mid = (lo+hi)//2
            if any(u >= v for _, u, v in terms(V, P, j, mid, scale)):
                hi = mid
            else:
                lo = mid
        winners = [k for k, u, v in terms(V, P, j, hi, scale) if u >= v]
        blocks.append((lo, hi, max(winners)))
        j = blocks[-1][-1]
    return blocks


def validate(V, P, scale, blocks):
    # Recompute every envelope factor directly from *all* predecessors.
    j = prev = 0
    for lo, hi, end in blocks:
        need(prev < lo < hi and hi-lo == 1, "radius order")
        need(all(u < v for _, u, v in terms(V, P, j, lo, scale, True)),
             "radius lower bound")
        attained = [k for k, u, v in terms(V, P, j, hi, scale, True) if u >= v]
        need(attained == [end], "ambiguous or wrong block")
        j, prev = end, hi
    need(j == len(V), "unfinished block system")


def scale_test():
    V = [3 + (i*13+5) % 7 for i in range(91)]
    for i, value in {7: 27, 15: 43, 37: 97, 78: 198}.items():
        V[i] = value
    scale = 1 << 58
    for P in (2, 12347, 10**6):
        blocks = build(V, P, scale)
        validate(V, P, scale, blocks)
        lo, hi, j = blocks[0]
        rejected(lambda: validate(V, P, scale, [(lo, hi, j+1)] + blocks[1:]),
                 "wrong block")
        rejected(lambda: validate(V, P, scale, [(lo-3, hi-3, j)] + blocks[1:]),
                 "radius too low")
        print("Block brackets for P =", P, "endpoints", [b[2] for b in blocks])


def spiral_test():
    # At the j-th predicted angle divide the series by its j-th term.
    # k=j+m then has relative phase exp(i*pi*(m + alpha*m*(m-1))).
    alpha = (sqrt(5)-1)/2
    def phase(m):
        return (-1 if m % 2 else 1) * cmath.exp(1j*pi*(alpha*(m*(m-1)) % 2))
    def compare(j):
        R, Q = j+0.5, sqrt(j+0.5)
        cutoff = ceil(13*Q)
        gaussian = [(phase(m)*cmath.exp(-0.5*((m-0.5)/Q)**2), (m-0.5)/Q)
                    for m in range(1-cutoff, cutoff+1)]
        corr = sum(a*u**3 for a,u in gaussian) / (6*sum(a*u for a,u in gaussian))
        center = j+1-corr
        def values(z):
            v, dv, pos, neg = 1, 0, 1, 1
            for m in range(1, cutoff+1):
                pos *= z/(j+m)
                neg *= (j-m+1)/z
                x, y = pos*phase(m), neg*phase(-m)
                v += x+y
                dv += m*(x-y)/z
            return v, dv
        z = complex(j+1)
        for _ in range(5):
            f, df = values(z)
            z -= f/df
        need(abs(values(z)[0]) < 1e-7, "Newton residual")
        return abs(z-center), abs(z-(center-0.5))
    sizes = (400, 800, 1600, 3200, 6400, 12800)
    errors = [compare(j) for j in sizes]
    need(max(j*e for j,(e,_) in zip(sizes,errors)) < 3, "spiral approximation")
    need(min(w for _,w in errors) > 0.45, "missing half-step control")
    print("Spiral diagnostic, max j * error", max(j*e for j,(e,_) in zip(sizes,errors)))


if __name__ == "__main__":
    variance_test()
    binomial_test()
    scale_test()
    spiral_test()
    print("PASS (examples only)")
