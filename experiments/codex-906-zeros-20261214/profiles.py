"""Finite tests for the continued-fraction and two-envelope reductions."""
from fractions import Fraction as Q
from itertools import product
from math import gcd


def need(condition):
    if not condition:
        raise ArithmeticError("profile identity failed")


def finite_fractions():
    # Stop one denominator before the exact rational terminator.
    blocks = queries = 0
    starts = (1, 2, 3, 7)
    for first, a, b, c in product(starts, range(1, 6), range(1, 5), (1, 4, 9)):
        h, H, k, K = 1, 0, 0, 1
        den = [K]
        for coeff in (first, a, b, c, 3):
            h, H = H, h + coeff*H
            k, K = K, k + coeff*K
            if K > den[-1]:
                den.append(K)
        need(gcd(H, K) == 1)
        # Every distance to an integer has common denominator K.
        def dist(q):
            t = q*H % K
            return min(t, K-t)
        for s, t in zip(den, den[1:]):
            need(dist(s) == min(map(dist, range(1, t))))
            need(dist(s)*t <= K <= dist(s)*(t+s))
            blocks += 1
        points = set()
        for q in den[:-1]:
            y = Q(q*K, dist(q))
            points.update((y/3, y, 3*y))
        for x in points:
            # Use a common exact integer comparison for both maxima.
            def score(q):
                return min(x/q, Q(K, dist(q)))
            best = max(map(score, den[:-1]))
            need(all(score(q) <= best for q in range(1, K)))
            queries += 1
    print(blocks, "best-approximation blocks and", queries, "support queries passed")


def envelopes():
    # Arbitrary increasing breakpoints, logs replaced by exact integers.
    # Scale the exponent by p to work only with integer slopes.
    checks = mutations = 0
    for p in (3, 4, 9):
        for steps in product((1, 3, 18), repeat=5):
            B = [0]
            for u in steps:
                B.append(B[-1]+u)
            d = [(p-1)*x-y for x,y in zip(B, B[1:])]
            L = [min(d[j:]) for j in range(len(d))]
            for t in range(B[1], B[-2]+B[-1]+1):
                raw = min(max((p-1)*t-p*y, c) for y,c in zip(B[1:],d))
                def split(suffix):
                    return max(min((p-1)*t-p*x, c) for x,c in zip(B,suffix))
                need(raw == split(L))
                # Dropping future convergents at every split can fail.
                mutations += raw != split(d)
                checks += 1
    need(mutations > 50)
    print(checks, "envelope comparisons,", mutations, "false local replacements rejected")


if __name__ == "__main__":
    finite_fractions()
    envelopes()
