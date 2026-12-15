"""Exact finite checker for the i=3 cover. Python 3.9+, standard library."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from math import comb, gcd, isqrt, prod
from pathlib import Path
import runpy

# Sorenson and Webster, https://doi.org/10.1090/mcom/3134
# The first composite strong pseudoprime to all twelve bases is this limit.
LIMIT = 318665857834031151167461
BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
SMALL = tuple(k for k in range(3, 1000, 2)
              if all(k % i for i in range(3, isqrt(k) + 1, 2)))


def prime(n):
    if n >= LIMIT:
        raise ValueError("prime test outside certified range")
    if n < 38:
        return n in BASES
    if n % 2 == 0:
        return False
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def split(n):
    """Brent-style Pollard rho. A failed attempt never counts as prime."""
    for c in range(1, 101):
        y = 2
        width = 1
        while width <= 262144:
            x = y
            for _ in range(width):
                y = (y*y + c) % n
            f = 1
            for _ in range(0, width, 128):
                z = y
                q = 1
                for _ in range(min(128, width)):
                    y = (y*y + c) % n
                    q = q * (x - y) % n
                f = gcd(n, q)
                if f > 1:
                    break
            if f == n:
                for _ in range(min(128, width)):
                    z = (z*z + c) % n
                    f = gcd(n, x-z)
                    if f > 1:
                        break
            if 1 < f < n and n % f == 0:
                return f
            if f != 1:
                break
            width *= 2
    raise ArithmeticError(f"could not split {n}")


def factors(n):
    """Sorted prime factors, with multiplicity, of an odd integer."""
    if n < 1 or not n % 2:
        raise ValueError(n)
    m = n
    out = []
    for p in SMALL:
        if p*p > m:
            break
        while m % p == 0:
            out.append(p)
            m //= p
    stack = [m] if m > 1 else []
    while stack:
        r = stack.pop()
        if prime(r):
            out.append(r)
        else:
            d = split(r)
            stack.extend((d, r // d))
    if prod(out) != n:
        raise ArithmeticError("factorization failed")
    return sorted(out)


def columns(n, D, fac):
    """All 4 <= j <= n/2 with D dividing j(j-1), using CRT idempotents."""
    roots = [0]
    for p, e in Counter(fac).items():
        q = p**e
        t = D // q
        delta = t * pow(t, -1, q)
        roots += [(j + delta) % D for j in roots]
    for r in roots:
        for j in range(r, n // 2 + 1, D):
            if j >= 4:
                yield j


def sweep(X, cover, save=None):
    if not 8 <= X <= LIMIT:
        raise ValueError("range exceeds deterministic prime bound")
    rows = sorted(cover(X))
    crt = t0 = direct = 0
    digest = sha256()
    for i, n in enumerate(rows):
        if n <= 28:
            for j in range(4, n // 2 + 1):
                direct += 1
                d = gcd(comb(n, 3), comb(n, j))
                if d & (d - 1) == 0:
                    raise ArithmeticError((n, j, d))
            continue
        if n % 4 or n > X:
            raise ArithmeticError("unexpected row")
        u = n // (n & -n)
        v = u // gcd(3, u)
        D = (n - 1) // gcd(3, n - 1)
        M = n // 2 - 1
        fac = factors(D)
        line = ' '.join(map(str, [n] + fac)) + '\n'
        digest.update(line.encode('ascii'))
        if save:
            save.write(line)
        for j in columns(n, D, fac):
            crt += 1
            if j % v == 0:
                t0 += 1
                if j * (j - 1) * (j - 2) % M == 0:
                    raise ArithmeticError(f"unresolved candidate n={n}, j={j}")
        if (i+1) % 10000 == 0:
            print("processed", i+1, "of", len(rows), "through", n, flush=True)
    print("bound", X, "rows", len(rows), "direct pairs", direct,
          "CRT columns", crt, "after v", t0, "unresolved", 0)
    print("factorization lines sha256", digest.hexdigest())


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("X", type=int)
    parser.add_argument("--cover", type=Path, default=Path(__file__).with_name("cover.py"))
    parser.add_argument("--save", type=Path)
    args = parser.parse_args()
    cover = runpy.run_path(str(args.cover))["cover"]
    if args.save:
        import gzip
        with gzip.open(args.save, 'xt', encoding='ascii', compresslevel=1) as f:
            sweep(args.X, cover, f)
    else:
        sweep(args.X, cover)
