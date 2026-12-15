"""Exact checks for the affine entropy bound in upper.md."""
from fractions import Fraction as F
from functools import lru_cache


@lru_cache(None)
def log_interval(x):
    """Enclose the natural logarithm by its atanh series."""
    if x <= 0:
        raise ValueError("nonpositive logarithm argument")
    y = (x - 1) / (x + 1)
    if abs(y) > F(3, 4):
        raise ValueError("argument outside the certified series range")
    s = F(0)
    z = y
    for j in range(40):
        s += 2 * z / (2 * j + 1)
        z *= y * y
    err = 2 * abs(z) / (81 * (1 - y * y))
    return s - err, s + err


def lower_bound(terms):
    """Return a lower bound for a linear combination of logarithms."""
    total = F(0)
    for coeff, arg in terms:
        lo, hi = log_interval(arg)
        total += coeff * (lo if coeff >= 0 else hi)
    return total


def negative_cross(success, failures, bias):
    return [(success, bias), (failures, 1 - bias)]


def margins(base, t, d):
    if not (0 < t < 1 and 0 < d <= 2 * t * (1 - t)):
        raise ValueError("invalid positive semidefinite kernel")
    u = (1 - t + d) / 2
    v = d / (2 - 2*t)
    s = (1 - t) / 2
    results = [lower_bound([(1, base)] + negative_cross(s, 1-s, s))]
    for c in (F(0), t):
        for q in (F(0), F(1)):
            # 4 log(base) - 4 L(c) - F_lin(c,q) + 2 J_lin(c,q)
            terms = [(4, base)]
            terms += negative_cross(4*c, 4*(1-c), t)
            terms += negative_cross(q, 1-q, d)
            terms += negative_cross(1-c+q, 1+c-q, u)
            terms += negative_cross(q/2, 1-c-q/2, v)
            terms += [(q-2*c, t-d/2), (-2+2*c+q, 1-t-d/2), (-2*q, d/2)]
            results.append(lower_bound(terms))
    return results


def main():
    base = F(1852641, 10**6)
    t = F(386165, 10**6)
    d = F(298055, 10**6)
    checks = margins(base, t, d)
    scale = 10**9
    if min(checks) <= F(1, scale):
        raise ArithmeticError("positive margin not certified")
    print("Lower bounds in billionths:", [int(x * scale) for x in checks])
    if min(margins(F(1852640, 10**6), t, d)) > 0:
        raise ArithmeticError("negative control accepted a smaller base")
    try:
        margins(base, F(1, 3), F(1, 2))
    except ValueError:
        pass
    else:
        raise ArithmeticError("negative control accepted a non-PSD kernel")
    print("Both negative controls rejected")


if __name__ == "__main__":
    main()
