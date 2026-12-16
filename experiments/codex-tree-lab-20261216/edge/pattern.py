"""Finite controls for the branching pattern construction. Python 3.9+."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import factorial, prod


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def example(strict=False):
    """Three leaves. Two path lengths are even, one needs parity padding."""
    return (Q(3 if strict else 2), (
        (Q(1, 2), ()),
        (Q(1), ((Q(2), ((Q(3), ()),)), (Q(1, 2), ()))),
    ))


def paths(tree, subcubic):
    a, children = tree
    require(a > 0 and len(children) <= 2, "invalid label or arity")
    if len(children) == 2:
        p = a * children[0][0] * children[1][0]
        require(p == 1 if subcubic else p >= 1, "binary costs")
    if not children:
        yield (a,)
    for child in children:
        for tail in paths(child, subcubic):
            yield (a,) + tail


def block(tree, counts, pad):
    """Retain exactly the prescribed leaf frequencies, then test on paths."""
    @lru_cache(None)
    def build(remaining):
        leaf = iter(range(len(remaining)))

        def step(node, depth):
            a, children = node
            if children:
                kept = tuple(c for c in (step(w, depth+1) for w in children)
                             if c is not None)
                return (a, kept) if kept else None
            i = next(leaf)
            if not remaining[i]:
                return None
            new = list(remaining)
            new[i] -= 1
            tail = (build(tuple(new)),) if any(new) else ()
            if depth % 2:
                tail = ((pad, tail),)
            return a, tail
        return step(tree, 1)
    return build(tuple(counts))


def derivative(path, start):
    """Value and derivative at x=0 under p_i=1-a_i x."""
    v, d = Q(start), Q(0)
    for a in path:
        v, d = 1-v, -d-a*(1-v)
    require(v == start, "odd terminal parity")
    return d


def typed_paths():
    total = 0
    for strict in (False, True):
        tree = example(strict)
        src = list(paths(tree, not strict))
        for counts in ((1, 1, 1), (1, 2, 3), (0, 2, 3), (3, 2, 4)):
            pad = Q(1, 37)
            dst = block(tree, counts, pad)
            A = sum(n*sum(p[::2]) for n, p in zip(counts, src))
            B = sum(n*(sum(p[1::2]) + pad*(len(p) % 2))
                    for n, p in zip(counts, src))
            size = 0
            for path in paths(dst, not strict):
                require(derivative(path, 0) == A, "wrong odd coefficient")
                require(derivative(path, 1) == -B, "wrong even coefficient")
                size += 1
            require(size == factorial(sum(counts))//prod(map(factorial, counts)),
                    "wrong multinomial count")
            total += size
    print("typed paths", total)


def odds():
    """Exact local targets, including unary joins and strict binary vertices."""
    R = 10**4
    activity = Q(R**3)

    def parent(children):
        return activity/prod(1+x for x in children)

    def visit(vertex):
        a, children = vertex
        values = [visit(w) for w in children]
        # At an exit, use one main child with test odds R.
        if not values:
            values.append(Q(R))
        if len(children) == 2 and a*children[0][0]*children[1][0] == 1:
            target = parent(values)
        else:
            target = R/a
            side = parent(values)/target - 1
            require(side > 0, "negative side odds")
            values.append(side)
        require(parent(values) == target, "odds recursion")

        # Shift one bracketing child at a time and check the parent ratio.
        steps = [parent([x*(101 if i < k else 99)/100
                         for i, x in enumerate(values)])
                 for k in range(len(values)+1)]
        require(steps[0] >= target >= steps[-1], "failed bracket")
        for x, y in zip(steps, steps[1:]):
            require(y <= x and 99*x <= 101*y, "expanded bracket")
        return target

    for strict in (False, True):
        visit(block(example(strict), (1, 2, 1), Q(1, 37)))
    for a, b in product((Q(1, 2), Q(1), Q(3)), repeat=2):
        before, after = a*R, b*R
        side = Q(8)
        other = activity / ((1+before)*(activity/((1+side)*after)-1)) - 1
        require(other > 0 and parent([parent([before, other]), side]) == after,
                "bad interface")


def interpolate():
    """Check the downward grid using integer counts instead of logarithms."""
    tests = 0
    for J in (21, 33, 47):
        depth = J//4
        for repeats in range(1, 9):
            blocks = 60**repeats * 10**(9-repeats)
            for i in range(33):
                height = 2*J + blocks.bit_length()
                wanted = Q(32+3*i, 32) * 2**height
                base = 2**J * blocks
                d = (wanted//base).bit_length()-1
                low = base * 2**d
                added = (wanted-low) * 2**depth // (3*low)
                actual = base * 2**(d-depth) * (2**depth+3*added)
                require(d >= J and 0 <= added <= 2**depth, "wrong levels")
                require(0 <= wanted-actual < 3*low//2**depth, "grid error")
                tests += 1
    print("interpolation cases", tests)


def negative():
    for trial in (lambda: list(paths(example(True), True)),
                  lambda: derivative((Q(1),), 0)):
        try:
            trial()
        except ArithmeticError:
            continue
        raise ArithmeticError("invalid control accepted")
    print("strict product at degree three and odd parity rejected")


if __name__ == "__main__":
    typed_paths()
    odds()
    interpolate()
    negative()
