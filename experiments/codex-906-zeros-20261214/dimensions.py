"""Rational diagnostics for digits, the charging inequality and dimension examples."""
from fractions import Fraction as F
from math import gcd


def need(ok):
    if not ok:
        raise ArithmeticError("continued-fraction check failed")


def canonical(a, q):
    digits = []
    while a:
        digit, rem = divmod(q, a)
        digits.append(digit)
        q, a = a, rem
    return tuple(digits)


def cylinder(word):
    a, b, p, q = 1, 0, 0, 1
    for digit in word:
        a, b = b, digit*b+a
        p, q = q, digit*q+p
    left, right = sorted([F(b, q), F(a+b, p+q)])
    need(right-left == F(1, q*(p+q)))
    return left, right, q


def children():
    tests = 0
    for K in (8, 17, 32):
        words = [canonical(a, q) for a in range(1, K) for q in range(K, 2*K)
                 if gcd(a, q) == 1]
        pool = set(words)
        need(len(pool) == len(words))
        for word in words:
            need(word[-1] >= 2)
            need(not any(word[:k] in pool for k in range(1, len(word))))
        for prefix in ((), (2,), (1, 3, 7), (17, 2, 1, 1)):
            lo, hi, Q = cylinder(prefix)
            intervals = sorted(cylinder(prefix+w) for w in words)
            for i, (x, y, q) in enumerate(intervals):
                need(K*Q <= q < 4*K*Q and lo <= x < y <= hi)
                if i:
                    need(x >= intervals[i-1][1])
                if i >= 2:
                    need(x-intervals[i-2][1] >= (hi-lo)/(32*K*K))
                tests += 1
    # A noncanonical last digit equal to one allows a proper prefix
    # at the same scale. These cylinders have overlapping interiors.
    x, y, q = cylinder((2, 2))
    X, Y, Q = cylinder((2, 2, 1))
    need(4 <= q < Q < 8 and x <= X < Y <= y)
    print(tests, "child cylinders, including checks on every skipped gap")


def charges():
    tests = 0
    for L in range(2, 9):
        for U4 in range(5, 4*L):
            U = F(U4, 4)
            S = L-U
            for h4 in range(4*L-U4, 4*(L-1)):
                H = F(h4, 4)
                A = (U-1)/(H*U-S)
                need(0 < A*S <= 1)
                for v4 in range(4*L-h4, U4+1):
                    v = F(v4, 4)
                    need(A*(L-v)+v-1 >= A*H*v)
                    tests += 1
                need(A*S == S/(H*U)*(A*S+U-1))
    # Fast endpoint is a separate case. Extending the interior
    # formula there gives a strictly smaller dimension.
    for h, fast, haus, pack in [(1, F(3,20), F(1,3), F(1,2)),
                               (F(3,2), F(9,44), F(1,2), F(3,4)),
                               (2, F(1,4), F(2,3), F(1))]:
        loss = 0 if h == 2 else F(1)/(2*h-1)
        need(F(3,4)*h/(4+h) == fast)
        need(F(2-loss)/3 == haus and F(2-loss)/2 == pack)
    need(F(2-F(1,3))/3 < F(2,3))
    print(tests, "charging comparisons and three dimension pairs")


if __name__ == "__main__":
    children()
    charges()
