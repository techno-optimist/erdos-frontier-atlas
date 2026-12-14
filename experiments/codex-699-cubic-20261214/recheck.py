"""Independent read-only replay of the i=3 compressed factor table, Python 3.9+.

This uses the same Sorenson-Webster twelve-base primality theorem as sweep.py.
No import of the search, cover or check scripts.
"""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
import argparse
import gzip


def check(ok, info):
    if not ok:
        raise ArithmeticError(info)


def root3(n):
    y = 1 << ((n.bit_length() + 2) // 3)
    while True:
        r = (2*y + n//(y*y))//3
        if r >= y:
            check(y**3 <= n < (y+1)**3, "cube root")
            return y
        y = r


def convergents(p, q, bound):
    h, k, x, y = 0, 1, 1, 0
    while q:
        c, r = divmod(p, q)
        h, k, x, y = x, y, h+c*x, k+c*y
        if y >= bound:
            return
        yield x, y
        p, q = q, r


def recovered(H, V):
    # Less than 1/(2v^2) away from the target B/v, so Legendre
    # forces it among the regular continued fraction convergents.
    Q = 256 * V**2
    a = 1
    while a*a*V**3 < 27*H:
        s = 1
        while a*a*s*V**3 < 27*H:
            p = root3(Q**3 * a*H//s)
            for B, v in convergents(p, Q, 2*V):
                if v >= V and a*v*v < 3*B and (H*v-1) % B == 0:
                    if s*B**3 + 3*B == a*v*v*(H*v-1):
                        yield v
            s += 1
        a += 1


def rows(X):
    results = set()
    for h in range(2, X.bit_length()):
        power = 1 << h
        for g in (1, 3):
            H = power*g//2
            V = 1
            while 2*H*V <= X and V**3 < 27*H:
                vals = (range(V+1 if V > 1 else 1, 2*V, 2)
                        if V < 64 or V**4 <= 27*H else recovered(H, V))
                for v in vals:
                    u = g*v
                    n = power*u
                    if 28 < n <= X and u%2 and gcd(u, 3) == g and v**3 < 27*H:
                        results.add(n)
                V *= 2
    return sorted(results)


@lru_cache(maxsize=32768)
def prime(p):
    # Sorenson and Webster, Math. Comp. 86 (2017), doi:10.1090/mcom/3134.
    check(2 <= p < 318665857834031151167461, "outside primality range")
    if p < 1000:
        return all(p % i for i in range(2, p) if i*i <= p)
    if p%2 == 0:
        return False
    d = p-1
    exponents = []
    while d%2 == 0:
        d //= 2
        exponents.append(d)
    for a in [2,3,5,7,11,13,17,19,23,29,31,37]:
        if pow(a,d,p) == 1:
            continue
        if all(pow(a,e,p) != p-1 for e in reversed(exponents)):
            return False
    return True


def inspect(n, fac, with_v=True):
    """Enumerate m=j/v by assigning each prime power to m or n/v-m."""
    u = n
    while u%2 == 0:
        u //= 2
    v = u//gcd(u,3) if with_v else 1
    D = (n-1)//gcd(3,n-1)
    check(prod(fac) == D and all(map(prime,fac)), ("invalid factor line",n))
    N = n//v
    divisors = [1]
    for p, e in Counter(fac).items():
        divisors += [t*p**e for t in divisors]
    for left in divisors:
        right = D//left
        # m = left*k, with left*k congruent to N modulo right.
        k0 = (N * pow(left,-1,right)) % right
        for k in range(k0, N//(2*left)+1, right):
            j = v*left*k
            if j < 4:
                continue
            check(3*j*(n-j) % (n-1) == 0, "CRT")
            M = (n-2)//2
            yield j, prod(gcd(M, j-i) for i in (0,1,2)) == M


def small(X):
    # Direct Lucas test using odd primes <= n for the first 21 rows.
    def divides(n,j,p):
        while j:
            if j%p > n%p:
                return True
            j //= p
            n //= p
        return False

    for n in range(8,min(29,X+1)):
        for j in range(4,n//2+1):
            check(any(prime(p) and divides(n,3,p) and divides(n,j,p)
                      for p in range(3,n+1,2)), ("small row",n,j))


def verify(X, file):
    check(8 <= X <= 318665857834031151167461, "range")
    small(X)
    expected = rows(X)
    after = 0
    digest = sha256()
    with gzip.open(file,'rb') as stream:
        for n in expected:
            line = stream.readline()
            digest.update(line)
            row, *fac = map(int,line.split())
            check(n == row, ("row mismatch",n,row))
            for j, ok in inspect(row,fac):
                after += 1
                check(not ok, ("unresolved",n,j))
        check(not stream.read(1), "extra row")
    print("PASS",X,"factored rows", len(expected), "columns after v", after)
    print("factorization lines sha256", digest.hexdigest())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("X",type=int)
    parser.add_argument("factors",type=Path)
    args = parser.parse_args()
    verify(args.X,args.factors)
