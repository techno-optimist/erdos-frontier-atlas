"""Independent exact identities for the phase, support and profile tests."""
from fractions import Fraction as Q
from itertools import product
from math import gcd


def require(cond):
    if not cond:
        raise ArithmeticError("failed identity")


def shifts():
    count = bad = 0
    for q in range(1, 18):
        for a in range(-q, q + 1):
            if gcd(a, q) > 1:
                continue
            # Work modulo 2*pi in units pi/(q*D).
            D = 97
            d = 3
            A = a*D+d
            for n, x, m in product((0, 2, 137), (2, 15, 4093), (-1, 0, 7)):
                angle = a*q*D + 2*m*D - 2*A*n - 2*d*x
                def phase(j):
                    return D*(a*j*j+a*j*q+2*m*j)
                for j in range(q):
                    require((phase(j+q)-phase(j)) % (2*q*D) == 0)
                    v = A*(n+j)**2 + angle*j
                    u = A*n*n - d*x*x + phase(j)
                    require(v == u + d*(j-x)**2)
                    bad += (v-u-d*(j+x)**2) % (2*q*D) != 0
                    count += 1
                for shift in range(1, q):
                    # Successive ratios of the correlation sum are nontrivial q-th roots.
                    e = phase(shift+1)-phase(1)-phase(shift)+phase(0)
                    require(e % (2*q*D) and (e*q) % (2*q*D) == 0)
    require(bad > 0)
    print("phase identities", count, "wrong Gaussian centers rejected", bad)


def blocks():
    count = 0
    for K in range(2, 64):
        for H in range(-K+1, K):
            if gcd(H, K) != 1:
                continue
            h, k, a, b = H, K, 0, 1
            den = []
            while k:
                c, r = divmod(h, k)
                h, k = k, r
                if not den:
                    den.append(1)
                    continue
                a, b = b, a+c*b
                if b > den[-1]:
                    den.append(b)
            require(den[-1] == K)
            def dist(q):
                return min(q*H % K, (-q*H) % K)
            # Check both support coefficients for every q.
            for s, t in zip(den, den[1:]):
                for q in range(s, t):
                    require(q >= s and dist(q) >= dist(s))
                    require(dist(s)*t <= K <= dist(s)*(t+s))
                    count += 1
    print("support comparisons", count)


def profile():
    count = bad = 0
    for gaps in product((1, 2, 9, 40), repeat=4):
        B = [0]
        for gap in gaps:
            B.append(B[-1]+gap)
        for p in (Q(2), Q(5, 2), Q(4), Q(37, 9)):
            a = 1-1/p
            d = [a*x-y/p for x, y in zip(B, B[1:])]
            L = [min(d[j:]) for j in range(len(d))]
            # All possible knots plus a midpoint in each line/constant interval.
            pts = set(Q(x+y) for x, y in zip(B, B[1:]))
            pts.update((x+y)/a for x in B for y in d)
            pts = sorted(t for t in pts if B[1] <= t <= B[-2]+B[-1])
            for t in pts+[(x+y)/2 for x,y in zip(pts, pts[1:])]:
                first = min(max(a*t-z, l) for z, l in zip(B[1:], d))
                second = max(min(a*t-x, l) for x, l in zip(B, L))
                require(first == second)
                bad += first != max(min(a*t-x, l) for x, l in zip(B, d))
                count += 1
    require(bad > 0)
    print("profile identities", count, "missing suffixes rejected", bad)


if __name__ == "__main__":
    shifts()
    blocks()
    profile()
