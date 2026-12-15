"""Produce a superset of rows that could fail the i=3 case of Erdős #699.

Standard library only. The output counts are NOT numbers of counterexamples.
"""
import argparse
from fractions import Fraction
from math import isqrt


def icbrt(x):
    """Floor of the nonnegative cube root, using integer binary search."""
    lo, hi = 0, 1 << ((x.bit_length() + 2) // 3)
    while hi - lo > 1:
        m = (lo + hi) // 2
        if m ** 3 <= x:
            lo = m
        else:
            hi = m
    return lo


def reconstruct(H, V, a, s):
    """Recover the only possible reduced B/v for this parameter box."""
    Q = 64 * V**2
    lower = icbrt(a * H * Q**3 // s)
    z = Fraction(lower, Q).limit_denominator(2 * V)
    B, v = z.numerator, z.denominator
    if V <= v < 2 * V and a * v**2 < 3 * B and (H * v - 1) % B == 0:
        if s * B**3 + 3 * B == a * v**2 * (H * v - 1):
            return B, v
    return None


def shell(H, V):
    """Return all reconstructed tuples in a shell, before any column checks."""
    assert V >= 64
    limit = (27 * H - 1) // V**3
    for a in range(1, isqrt(limit) + 1):
        for s in range(1, limit // a**2 + 1):
            result = reconstruct(H, V, a, s)
            if result is not None:
                B, v = result
                yield v, B, a, s


def cover(X, baseline=False):
    """Return rows n <= X. Baseline uses only v**3 < 27 H for n divisible by 4."""
    rows = set(range(8, min(X, 28) + 1))
    for g in (1, 3):
        H = 2 * g
        while 2 * H <= X:
            vmax = min(X // (2 * H), icbrt(27 * H - 1))
            V = 1
            while V <= vmax:
                if baseline or V < 64 or 27 * H >= V**4:
                    candidates = range(V, min(2 * V, vmax + 1))
                else:
                    candidates = (v for v, B, a, s in shell(H, V))
                for v in candidates:
                    if v <= vmax and v % 2 and (g == 3 or v % 3) and 2 * H * v >= 8:
                        rows.add(2 * H * v)
                V *= 2
            H *= 2
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('X', type=int, help='inclusive upper limit, e.g. 10000000000000000000')
    parser.add_argument('--list', action='store_true', help='print the candidate rows')
    parser.add_argument('--baseline', action='store_true', help='also count rows before reconstruction')
    args = parser.parse_args()
    rows = cover(args.X)
    print('X =', args.X)
    if args.baseline:
        baseline = cover(args.X, baseline=True)
        if not rows <= baseline:
            raise AssertionError('unexpected row')
        print('Rows before reconstruction =', len(baseline))
    print('Rows in the cover =', len(rows))
    if args.list:
        for n in sorted(rows):
            print(n)
