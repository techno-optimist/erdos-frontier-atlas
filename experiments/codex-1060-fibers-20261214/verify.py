"""Exact finite sanity checks on the P1060 proof. No proof of the limits is implied."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod
import json


def check(ok, message):
    if not ok:
        raise ValueError(message)


def factor(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            n //= p
            out[p] = out.get(p, 0) + 1
        p += 1
    if n > 1:
        out[n] = 1
    return out


def sigma(n):
    return prod(sum(p**i for i in range(e+1)) for p, e in factor(n).items())


def certify_pair(a, b):
    """Require all hypotheses of the separation lemma, then verify its conclusions."""
    check(a != b and min(a,b) > 0, 'need distinct positive inputs')
    A, B = factor(a), factor(b)
    varying = {p for p in A.keys() | B.keys() if A.get(p, 0) != B.get(p, 0)}
    for p in varying:
        s, t = sorted((A.get(p, 0)+1, B.get(p, 0)+1))
        check(t % s == 0, 'incomparable shifted exponents')
    bound = prod(F(p,p-1) for p in varying)
    check(bound < 4, 'product bound')
    g = gcd(a,b)
    S, T = F(sigma(a),sigma(g)), F(sigma(b),sigma(g))
    check(S.denominator == T.denominator == 1, 'nonintegral ratio')
    check(1 < S*T/((a//g)*(b//g)) < bound, 'abundancy')
    check(a*sigma(a) != b*sigma(b), 'separation')


def check_mixed():
    # The direction changes between 5 and 7. gcd contains both primes.
    certify_pair(5**3*7**2, 5*7**5)
    # The naive version allowing arbitrary positive exponents accepts 12 and 14.
    check(12*sigma(12) == 14*sigma(14) == 336, 'control is not a collision')
    check(F(2)*F(3,2)*F(7,6) < 4, 'bad control')
    try:
        certify_pair(12,14)
    except ValueError as error:
        check(str(error) == 'incomparable shifted exponents', 'wrong rejection')
    else:
        raise ValueError('false generalization accepted')


def check_chains():
    for a in range(1,81):
        blocks = {}
        for j in range(1,a+1):
            key = (j+1)//((j+1) & -(j+1))
            blocks.setdefault(key,[0]).append(j)
        check(sorted(v[1] for v in blocks.values()) == [1,*range(2,a+1,2)], 'chain starters')
        for block in blocks.values():
            check(all((t+1) % (s+1) == 0 for s,t in combinations(block,2)), 'chain')
    # B=1/2+1/sqrt(2). Work in Q(sqrt(2)) as pairs, x+y*sqrt(2).
    B = (F(1,2),F(1,2))
    B2 = (B[0]**2+2*B[1]**2, 2*B[0]*B[1])
    check(B2 == (F(3,4),F(1,2)), 'Z4=B^2')
    check(F(7,5)**2 < 2 and (1+F(7,5))/2 > 1+F(1,8), 'B-1 exceeds next increment')
    # Descending prime refinement. Test the exact four rational inequalities.
    t, lam = F(709,1000), F(5463,5000)
    for c in (2,4,6):
        Z = t+sum(t**j for j in range(2,c+1,2))
        if c == 6:
            check(1 < Z < lam**6, 'ordinary branch')
        else:
            check(0 < Z-1 < t, 'chain weight')
            check(1+(Z-1)/lam < lam**c, 'discounted branch')
    check(t+t*t/(1-t*t) < lam**7, 'ordinary tail')
    # Odd n. Bound b=1..7 directly and b>=8 by a geometric tail.
    u = F(23,40)
    D = u+u**2+u**3
    check(D > 1 and 9 % 3 == 0, 'odd weights')
    for b in range(1,9):
        Z = sum(u**j for j in range(1,b+1) if j != 4) if b < 8 else u/(1-u)-u**4
        check(max(1,Z)**3 <= D**b, 'odd inequality')


def counterexample():
    primes = (3,5,7,11,13)
    N = prod(p*p*(1+p+p*p) for p in primes)
    forced = set()
    for mask in product((0,1),repeat=len(primes)):
        P = prod(p*p for p,keep in zip(primes,mask) if keep)
        check(N % (P*sigma(P)) == 0, 'subset divisibility')
        forced.add(P)
    check(len(forced) == 2**len(primes), 'subset count')
    # Exhaust all divisors independently, as k*sigma(k)=N implies k|N.
    factors = factor(N)
    totals = []
    preimages = []
    count = 0
    for es in product(*(range(a+1) for a in factors.values())):
        k = prod(p**e for p,e in zip(factors,es))
        h = k*prod((p**(e+1)-1)//(p-1) for p,e in zip(factors,es))
        count += 1
        if 1 not in es and N % h == 0:
            totals.append(k)
        if h == N:
            preimages.append(k)
    check(forced <= set(totals), 'missing cores')
    check(preimages == [prod(p*p for p in primes)], 'unexpected fiber')
    return dict(n=N, divisors=count, B=len(totals), subset_cores=len(forced), preimages=preimages)


if __name__ == '__main__':
    check_mixed()
    check_chains()
    print(json.dumps(dict(node='P1060', adjacent='S:gap:1060:14634be7',
                          finite_checks='PASS', negative_control='rejected 12 and 14',
                          sample=counterexample()),sort_keys=True))
