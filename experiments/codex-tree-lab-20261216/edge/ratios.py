"""Finite polynomial and logarithm checks for ratios.md."""
from fractions import Fraction as Q
from math import comb

if not __debug__:
    raise RuntimeError("These controls need assertions. Run without -O.")


def multiply(*factors):
    p = [1]
    for f in factors:
        q = [0] * (len(p) + len(f) - 1)
        for i, a in enumerate(p):
            for j, b in enumerate(f):
                q[i+j] += a*b
        p = q
    return p


def check(numerator, denominator):
    # Compare (9+7t-3t^2)^3 * denominator against 8^3 * numerator.
    polynomial = multiply(*([[9, 7, -3]]*3), denominator)
    for i, value in enumerate(numerator):
        polynomial[i] -= 8**3 * value
    degree = len(polynomial) - 1
    # Substitute t=z/(1+z), clearing (1+z)^degree.
    out = [
        sum(a * comb(degree-i, k-i) for i, a in enumerate(polynomial[:k+1]))
        for k in range(degree+1)
    ]
    assert min(out) > 0
    print(f"degree {degree}, smallest transformed coefficient {min(out)}")


if __name__ == "__main__":
    a, b, c = [3, 4], [4, 1], [3, 0, 0, 1]
    check(multiply(a, b, b), multiply([12], c))
    check(multiply(b, a, a), multiply([4], c, c))

    x = Q(1, 3)
    lo = 2 * sum(x**i / i for i in range(1, 11, 2))
    hi = lo + 2*x**11 / (11 * (1 - x*x))
    assert Q(23, 16) < 1/hi < 1/lo and (1/lo)**3 < Q(16, 5)
    print("23/16 < 1/log(2) < (16/5)^(1/3)")
