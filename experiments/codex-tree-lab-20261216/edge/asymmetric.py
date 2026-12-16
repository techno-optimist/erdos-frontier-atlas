"""Optional rational checks of constants and recursion in asymmetric.md."""
from fractions import Fraction as Q
from itertools import product


def check(condition):
    if not condition:
        raise ArithmeticError("check failed")


def exp_bounds(t):
    """Bracket exp(t) for nonnegative t by Taylor + a geometric remainder."""
    check(0 <= t <= 8)
    a = s = Q(1)
    for n in range(1, 33):
        a *= t / n
        s += a
    return s, s + a * t / (33 - t)


def check_constants():
    c, C = Q(231, 1000), Q(232, 1000)
    check(exp_bounds(3*c)[1] < 2 < exp_bounds(3*C)[0])
    e = exp_bounds(Q(1))[0]
    check(6/(e*c**2) < 64)
    check(8/(e**2*c**2) < 21)
    check(Q(126, 64) < Q(200, 101))
    check(3**3 * Q(64, 4) > 6**3)
    check(Q(2, 5)**3 * Q(27, 4) > (3*C)**3)

    # Taylor's inequality 1-exp(-t) >= t-t^2/2 for t>=0.
    check(Q(2, 5)/(6*16) < Q(1, 5))
    tail = 2 / exp_bounds(32*c)[0]
    check(16*tail < Q(9, 10)*c/6)
    check(32*c > 1)
    check(Q(12, 5)**2 < 6)
    check(2 / exp_bounds(Q(1, 3))[1] > 1+tail)

    # Crude tails cutting the compact set in section 3.
    check(c*100 > 1)
    check(2/exp_bounds(5*c)[0]**40 < c / 10000)


def check_recursion():
    # In each tuple keep normalized label, then children. Enumerate path
    # costs in exponents of z=exp(-c/sqrt(K)), allowing rational evaluation.
    def exponents(tree, d, odd):
        v, children = tree[0], tree[1:]
        a = v * d * (1 if odd else 2)
        check(a == int(a))
        if not children:
            yield int(a)
            return
        check(len(children) == 2)
        check(v * children[0][0] * children[1][0] == (1 if odd else d*d))
        for child in children:
            for b in exponents(child, d, not odd):
                yield int(a) + b

    tested = 0
    for d, z in product((2, 3, 5, 8), (Q(7, 8), Q(15, 16))):
        tree = (1,)
        leaf = (Q(1, d),)
        rare = (d*d, leaf, leaf)
        m = z**d
        g = 2*z**(d**3+2)
        for _ in range(5):
            branch = (1, tree, rare)
            tree = (1, branch, branch)
            m = 2*z**(3*d) * (m+g)
            check(sum(z**i for i in exponents(tree, d, True)) == m)
            tested += 1
    return tested


if __name__ == "__main__":
    check_constants()
    print("PASS rational constants, %d direct mass checks" % check_recursion())
