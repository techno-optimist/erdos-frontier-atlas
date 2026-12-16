"""Finite examples of the recursion in finite.md. Python 3.9+."""
from fractions import Fraction as Q
from functools import lru_cache

LABELS = (Q(1, 2), Q(1), Q(2))


def require(ok):
    if not ok:
        raise ArithmeticError("finite support check failed")


def enumerate_costs(depth, equality):
    """List the complete leaf-cost vectors without using the value recursion."""
    @lru_cache(None)
    def costs(j, parity, a):
        charge = a * (4 if parity == 0 else 2)
        require(charge.denominator == 1)
        v = charge.numerator
        answers = [(v,)]
        if j:
            for b in LABELS:
                for left in costs(j-1, 1-parity, b):
                    answers.append(tuple(v+x for x in left))
                    for d in LABELS:
                        if a*b*d < 1 or (equality and a*b*d > 1):
                            continue
                        for right in costs(j-1, 1-parity, d):
                            answers.append(tuple(v+x for x in left + right))
        return answers
    return {(s, a): costs(depth, s, a) for s in (0, 1) for a in LABELS}


def recurse(depth, equality, base):
    w = {}
    for j in range(depth+1):
        new = {}
        for s in (0, 1):
            charges = {a: base**int((4 if s == 0 else 2)*a) for a in LABELS}
            for a in LABELS:
                value = Q(1)
                if j:
                    for b in LABELS:
                        value = max(value, w[1-s, b])
                        for d in LABELS:
                            if a*b*d == 1 or (a*b*d >= 1 and not equality):
                                value = max(value, w[1-s, b]+w[1-s, d])
                new[s, a] = charges[a]*value
        w = new
    return w


def run():
    tests = shapes = 0
    for equality in (True, False):
        rows = enumerate_costs(2, equality)
        shapes += sum(map(len, rows.values()))
        last = Q(0)
        for t in (Q(1, 2), Q(3, 4), Q(4, 5), Q(9, 10)):
            # t = 2**(-1/z), so that every weight here is rational.
            powers = [t**i for i in range(25)]
            w = recurse(2, equality, t)
            for key, vectors in rows.items():
                brute = max(sum(powers[i] for i in v) for v in vectors)
                require(brute == w[key])
                tests += 1
            val = max(w.values())
            require(val > last)
            if t == Q(1, 2):
                require(val < 1)
            last = val
        require(last > 1)
    print("PASS", shapes, "labeled trees with root parity,", tests, "exact maxima")


if __name__ == "__main__":
    run()
