"""Rational enclosures for rooted-contrast.md. Python 3.9+."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial, prod
from pathlib import Path
from runpy import run_path


def check(value):
    if not value:
        raise ArithmeticError("contrast check failed")


def load(name):
    return run_path(str(Path(__file__).with_name(name)))


def taylor(x, n):
    return sum(x**i / factorial(i) for i in range(n + 1))


# The tail beyond degree 24 for exp(1) is below 1/24!.
E0 = taylor(F(1), 24)
E1 = E0 + F(1, factorial(24))
H0 = F(109428317819916, 10**13)
H1 = H0 + F(1, 10**13)
check(H0**3 < 24 * E0**4 < 24 * E1**4 < H1**3)


def tails():
    # Check exp(.85 b) b! > H^(b-1), H=exp(C).
    lower = taylor(F(17, 20), 22)
    for b in (2, 8):
        check(lower**b * factorial(b) > H1**(b-1))
    check(9 * lower > H1)
    r = 1 / taylor(F(3, 20), 14)
    ratio = r * F(257, 256)**2
    check(ratio < 1)
    check(9 * 256**2 * r**256 / (1 - ratio) < F(1, 10**10))
    check(9 * E0**-2 / (1 - 1/E0) < 2 and E1**2 < 9)
    delta = 9 * E0**-33 / (1 - 1 / E0)
    check(delta < 1 and 1 / (1 - delta) < 1 + F(1, 10**12))


@lru_cache(None)
def ordered_den(t):
    return factorial(len(t)) * prod(ordered_den(u) for u in t)


def data(ordered):
    api = load("rooted_orbits.py")
    if ordered:
        trees = load("rooted_plane.py")["trees"]
        shapes = (t for n in range(1, 12) for t in trees(n))
        den = ordered_den
    else:
        shapes = load("rooted.py")["trees"](11)
        den = api["automorphisms"]
    count = Counter((api["order"](t), len(t), den(t)) for t in shapes)
    for n in range(1, 12):
        check(sum(F(k, d) for (s, _, d), k in count.items() if s == n)
              == F(n**(n-1), factorial(n)))
    return count


def constant(count, ordered, upper):
    # Enclose K by evaluating every nonnegative term on the same side.
    scale = 10**28
    e, h = (E0, H1) if upper else (E1, H0)

    def outward(x):
        p, rem = divmod(x.numerator * scale, x.denominator)
        return F(p + int(upper and rem != 0), scale)

    @lru_cache(None)
    def normalized(q, b):
        r = outward(e**-q)
        terms = [k * r**(s-1) /
                 (d**q * (comb(deg+b, b)**(q-1) if ordered else 1))
                 for (s, deg, d), k in count.items()]
        value = sum(outward(x) for x in terms)
        if upper:
            tail = outward(E0**(1-q))
            value += outward(tail**11 / (1 - tail))
        return value

    @lru_cache(None)
    def level(q, b):
        z = outward(e**-q) * normalized(q, 1)
        check(0 < z < 1)
        return outward(normalized(q, b) / (1 - z))

    factors = load("rooted_scales.py")["factors"]
    total = 0
    for v in (1, 4, 16, 64):
        for seq in factors(v):
            if seq and seq[-1] == 4:
                continue
            seq += (4,) * 4
            q, term = 1, F(1)
            for b, nxt in zip(seq, seq[1:]):
                if b != 4:
                    factor = h**(b-1) / (e**b * factorial(b))
                    term *= outward(factor**q)
                q *= b
                if q <= 32:
                    term *= level(q, nxt)
            check(q > 32)
            total += term
    if upper:
        total = total * (1 + F(1, 10**12)) + F(1, 10**10)
    return h * total


def main():
    tails()
    for name, lower in [("S", 18467), ("M", 19669)]:
        ordered = name == "S"
        count = data(ordered)
        lo = constant(count, ordered, False)
        hi = constant(count, ordered, True)
        check(F(lower, 1000) < lo <= hi < F(lower+2, 1000))
        print(name, "shapes", sum(count.values()), "limits in 10^-6 units",
              lo * 10**6 // 1, -(-hi * 10**6 // 1))
    diff = taylor(F(-18469, 19000), 11) - taylor(F(-19669, 19000), 12)
    check(diff > F(23, 1000))
    print("lower bound in 10^-6 units", diff * 10**6 // 1)


if __name__ == "__main__":
    main()
