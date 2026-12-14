"""Finite part of the k >= 3 rising-binomial exclusion. Standard Python 3."""
from math import comb, isqrt, prod


def forbidden(k, p):
    # Normalize by m at a root of P=m*B+b, with signed coefficient z=b*m.
    period = p
    while period <= k:
        period *= p
    B = [comb(i+k-1, k) % p for i in range(period)]
    excluded = set()
    for i, h in enumerate(B):
        if not h:
            continue
        x, y, w = ((B[(i+j) % period] - h) % p for j in (-2, -1, 1))
        if not y or not w or not any(
            v*v % p == -y*w % p and
            any(u*(u+y) % p == x*v % p for u in range(p))
            for v in range(p)
        ):
            excluded.add(-pow(h, -1, p) % p)
    return excluded


def main():
    primes = [n for n in range(2, 4913)
              if all(n % i for i in range(2, isqrt(n) + 1))]
    cases = []
    for k in range(3, 4913):
        divisor = prod(p for p in primes if 2*k < 3*p and p <= k-2)
        candidates = {s*m for s in (-1, 1) for m in range(divisor, 3*k**3, divisor)}
        if not candidates:
            continue
        count = len(candidates)
        for p in primes:
            if p > 101:
                raise AssertionError((k, sorted(candidates)))
            bad = forbidden(k, p)
            candidates = {z for z in candidates if z % p not in bad}
            if not candidates:
                break
        cases.append((k, count, p))
    print('k needing residue tests:', len(cases), 'largest k:', max(t[0] for t in cases))
    print('signed candidates:', sum(t[1] for t in cases), 'largest prime:', max(t[2] for t in cases))
    print('largest-prime cases:', [t for t in cases if t[2] >= 79])
    print('no survivors')


if __name__ == '__main__':
    main()
