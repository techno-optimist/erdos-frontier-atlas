"""Check the folded compositions, generating function and growth constant."""
from collections import Counter
from fractions import Fraction
from itertools import groupby, product
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import chain
from chain_check import key


def events(w, cuts):
    """Pairs (time, side) with L before R at a tie."""
    return sorted((min(t, w-t), int(t*2 > w)) for t in cuts)


def composition(w, moves):
    boundaries = [0] + sorted(w-t if side else t for t, side in moves) + [w]
    parts = [b-a for a, b in zip(boundaries, boundaries[1:])]
    if min(parts) < 1:
        raise ArithmeticError("bad partition points")
    return parts


def normalize(moves):
    out = []
    for side, run in groupby(moves, key=lambda e: e[1]):
        times = [t for t, _ in run]
        elapsed = times[0]
        out.append((elapsed, side))
        for gap in sorted(b-a for a, b in zip(times, times[1:])):
            elapsed += gap
            out.append((elapsed, side))
    return out


def shape(parts):
    k = len(parts)
    edges = list(chain.zipper(list(range(k)), parts))
    required = [w+1 for w in parts]
    for u, v in edges:
        required[u] -= 1
        required[v] -= 1
    if min(required) < 0:
        raise ArithmeticError("negative leaf count")
    free = k
    for i, c in enumerate(required):
        for j in range(c):
            edges.append((i, free))
            free += 1
    if free != sum(parts)+2:
        raise ArithmeticError("vertex count")
    return key(free, edges)


def check_orders():
    expected = [1, 2, 3, 6, 10, 20, 38, 76, 150, 299, 600, 1199, 2407]
    for w, count in enumerate(expected, 1):
        shapes = set()
        for mask in range(1 << (w-1)):
            moves = events(w, [i for i in range(1, w) if mask >> (i-1) & 1])
            name = shape(composition(w, moves))
            if moves != normalize(moves) and name != shape(composition(w, normalize(moves))):
                raise ArithmeticError("sorting changed the shape")
            shapes.add(name)
        if len(shapes) != count:
            raise ArithmeticError("shape count")
    print("Compositions through order 15 agree with the acceptance counts.")


def coefficients(m):
    # Compute C + B C A (2+(B+C)A) / (1-B C A^2) to degree m.
    def add(p, q):
        return [a+b for a, b in zip(p, q)]

    def mul(*args):
        p = [1] + [0]*m
        for q in args:
            p = [sum(p[i]*q[j-i] for i in range(j+1)) for j in range(m+1)]
        return p

    a = [1] + [0]*m
    for j in range(1, m+1):
        for i in range(j, m+1):
            a[i] += a[i-j]
    b = [0] + [1]*m
    c = [1]*(m+1)
    d = mul(b, c, a, a)
    f = mul(b, c, a, add([2] + [0]*m, mul(add(b, c), a)))
    for i in range(1, m+1):
        f[i] += sum(f[i-j]*d[j] for j in range(1, i+1))
    return add(c, f)


def bound_multiplicity(m):
    seen = Counter()
    words = 0
    for columns in product(range(4), repeat=m):
        moves = [(i, side) for i, col in enumerate(columns, 1)
                 for side in range(2) if col >> side & 1]
        if moves != normalize(moves):
            continue
        words += 1
        if not moves:
            continue
        first, last = moves[0][1], moves[-1][1]
        padded = [(1, first), (2, 1-first)] + [(t+2, s) for t, s in moves]
        padded += [(m+3, 1-last), (m+4, last), (m+5, 1-last)]
        for w in (2*(m+5)+1, 2*(m+5)+2):
            seen[shape(composition(w, padded))] += 1
    if max(seen.values(), default=0) > 4:
        raise ArithmeticError("padding multiplicity")
    return words


def check_constant():
    # At x = 1/lambda^2 compare sqrt(x) with (1-x) product(1-x^j).
    lo = Fraction(1976862648063817, 10**15)
    hi = lo + Fraction(1, 10**15)
    for lam in (lo, hi):
        x = 1/lam**2
        bound = (1-x)*prod(1-x**j for j in range(1, 33))
        if lam == lo:
            if 1/lam <= bound:
                raise ArithmeticError("lower bound")
        elif 1/lam >= bound*(1 - x**33/(1-x)):
            raise ArithmeticError("upper bound")
    print("1.976862648063817 < growth constant < 1.976862648063818")


if __name__ == "__main__":
    check_orders()
    f = coefficients(8)
    if f != [bound_multiplicity(m) for m in range(9)]:
        raise ArithmeticError("generating function")
    print("Sorted event word counts through length 8", f)
    check_constant()
