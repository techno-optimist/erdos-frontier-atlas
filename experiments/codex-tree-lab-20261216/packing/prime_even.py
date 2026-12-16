"""Finite controls for prime-even.md. Standard library, Python 3.9+."""

from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt
from random import Random


def check(ok):
    if not ok:
        raise ArithmeticError("prime step check failed")


def step(p, d):
    return min(d % p, (-d) % p)


def vertex(p, row, position):
    z, g = row
    return (z + position * g) % p


def solve(p, profile):
    # Search directly for disjoint roots and anchors. Normalize the special
    # origin and step to 0 and 1 by a global affine relabeling.
    m = p // 2
    x = p
    A, B = profile[0]
    a, b = (A if A or B else 2), p - B
    paths = {2: [p - 1, 0, 1], p: [0, x, *range(1, p)]}
    positions = {2: a, p: b}
    roots = (1 << paths[2][a]) | (1 << paths[p][b])
    anchors = 3
    ordinary, choices = {}, {}
    for short in range(3, m + 2):
        long = p + 2 - short
        A, B = profile[short - 2]
        a, b = short - A, long - B
        if a - 2 + b == p:
            b = 0
        check(0 < a - 2 + b < p)
        positions[short], positions[long] = a, b
        options = []
        for g in range(2, p - 1):
            for z in range(2, p):
                u, v = vertex(p, (z, g), a - 2), vertex(p, (z, g), -b)
                mask = (1 << u) | (1 << v)
                if not mask & roots:
                    options.append((1 << step(p, g), 1 << z, mask, z, g))
        choices[short] = options

    def dfs(used, labels, slots):
        if len(ordinary) == m - 1:
            return True
        available = None
        for key, options in choices.items():
            if key in ordinary:
                continue
            keep = [op for op in options
                    if not (used & op[0] or slots & op[1] or labels & op[2])]
            if not keep:
                return False
            if available is None or len(keep) < len(available):
                selected, available = key, keep
        for bit, slot, mask, z, g in available:
            ordinary[selected] = z, g
            if dfs(used | bit, labels | mask, slots | slot):
                return True
            del ordinary[selected]
        return False

    if not dfs(2, roots, anchors):
        return False
    nonanchors = set(range(2, p)) - {z for z, g in ordinary.values()}
    for short in sorted(ordinary, reverse=True):
        long = p + 2 - short
        row = ordinary[short]
        arc = [vertex(p, row, t) for t in range(short - 1)]
        u = min(nonanchors - set(arc))
        nonanchors.remove(u)
        paths[short] = [u, x, *arc]
        paths[long] = [vertex(p, row, -t) for t in range(long + 1)]
    paths[1] = [x, nonanchors.pop()]
    positions[1] = 0
    check(not nonanchors)
    free = set(range(p + 1)) - {path[positions[j]] for j, path in paths.items()}
    check(len(free) == 1)
    paths[0] = [free.pop()]
    positions[0] = 0

    # Independent edge and orbit check.
    edges = set(combinations(range(p + 1), 2))
    labels = set(range(p + 1))
    for j in range(p + 1):
        path = paths[j]
        check(len(set(path)) == len(path) == j + 1)
        if j >= 2:
            short = min(j, p + 2 - j)
            expected = profile[short - 2][int(j != short)]
            check(min(positions[j], j - positions[j]) == expected)
        labels.remove(path[positions[j]])
        for u, v in zip(path, path[1:]):
            edges.remove(tuple(sorted((u, v))))
    check(not edges and not labels)
    return True


def examples():
    rng = Random(20261216)
    count, failures = 0, set()
    for p in (5, 7, 11, 13, 17, 19):
        rows = list(range(2, p // 2 + 2))
        options = [list(product(range(1 + i // 2), range(1 + (p + 2 - i) // 2)))
                   for i in rows]
        if p <= 7:
            samples = product(*options)
        else:
            # Every pattern of equal or distinct root and anchor in the
            # ordinary requests. Choose (0,0) for tied, (0,1) for untied.
            samples = [[rng.choice(options[0]), *tail]
                       for tail in product(((0, 0), (0, 1)), repeat=len(rows) - 1)]
            samples.extend([[rng.choice(arm) for arm in options] for _ in range(20)])
        for profile in samples:
            if solve(p, profile):
                count += 1
            else:
                failures.add((p, tuple(profile)))
    check(failures == {(5, ((0, 2), (1, 1))), (5, ((0, 2), (1, 2)))})
    return count, len(failures)


def switches():
    # Normalize w=0, w'=2, so a+b=1. Check every choice of untied
    # coefficients, including exceptional -1 and 2, on both switches.
    p = 43
    count = 0
    for lam, mu in product(range(2, p), repeat=2):
        def coefficients(c):
            if c in (2, p - 1):
                return (p - 1, 3)
            return (c, (1 + c) % p)

        for a in range(1, p):
            b = (1 - a) % p
            if not b or step(p, a) == step(p, b):
                continue
            path = [0, a, 2 * a % p, (2 - b) % p, 2]
            if len(set(path)) < len(path):
                continue
            c, c1 = coefficients(lam)
            d, d1 = coefficients(mu)
            possible = [c * a % p, c1 * a % p,
                        (2 - d1 * b) % p, (2 - d * b) % p]
            if len(set(possible)) < 4:
                continue
            for i, anchor in enumerate(possible):
                u, v = path[i:i + 2]
                coeff = lam if i < 2 else mu
                check(anchor in ((u + coeff * (v - u)) % p, (v + coeff * (u - v)) % p))
            count += 1
            break
        else:
            raise ArithmeticError("no switch")
    return count


def correction(p, tied, red, coeffs, shifts):
    # A small synthetic main pool with W={0,...,p-2}. All initial masses
    # and all entries of the solved system are rational numbers.
    M = p // 2
    W = range(2 * M)
    green = sorted(set(W) - red)
    B = max(len(green), (5 * M + 3) // 4)
    theta = F(M, B)
    size = 2 * M + B
    masses, totals = [], []
    matrix = [[F(0)] * size for _ in range(size)]
    loads = [F(0)] * size

    def common(x):
        return M if x in red else M + 2 * tied

    for i in range(M):
        row = []
        for x in W:
            for sign in (-1, 1):
                step0 = shifts[i] * sign
                y = (x + step0) % p
                if y not in W:
                    continue
                if i < tied:
                    if x not in red:
                        continue
                    for slot in range(B):
                        slot_num = M * len(green)
                        if slot < len(green):
                            slot_num -= B * (M - tied)
                        check(slot_num > 0)
                        row.append(((x, y, 2 * M + slot), common(y) * slot_num))
                else:
                    z = (x + coeffs[i] * step0) % p
                    if z in green:
                        row.append(((x, y, 2 * M + green.index(z)), common(x) * common(y)))
        total = sum(c for edge, c in row)
        if not total:
            return False
        counts = [0] * size
        joint = [[0] * size for _ in range(size)]
        for edge, weight in row:
            for x in edge:
                counts[x] += weight
                for y in edge:
                    joint[x][y] += weight
        for x in range(size):
            loads[x] += F(counts[x], total)
            for y in range(size):
                matrix[x][y] += F(total * joint[x][y] - counts[x] * counts[y], total ** 2)
        totals.append(total)
        masses.append(row)

    target = [F(1)] * (2 * M) + [theta] * B
    for x in range(size):
        matrix[x].append(target[x] - loads[x])
    matrix[2 * M - 1] = [F(int(i < 2 * M)) for i in range(size)] + [F(0)]
    matrix[-1] = [F(int(i >= 2 * M)) for i in range(size)] + [F(0)]
    for i in range(size):
        k = next((j for j in range(i, size) if matrix[j][i]), None)
        if k is None:
            return False
        matrix[i], matrix[k] = matrix[k], matrix[i]
        pivot = matrix[i][i]
        matrix[i] = [a / pivot for a in matrix[i]]
        for j in range(size):
            if i != j and matrix[j][i]:
                scale = matrix[j][i]
                matrix[j] = [a - scale * b for a, b in zip(matrix[j], matrix[i])]
    solution = [row[-1] for row in matrix]
    values = [F(0)] * size
    positive = True
    for total, row in zip(totals, masses):
        shifts0 = [sum(solution[j] for j in edge) for edge, _ in row]
        mean = sum(weight * z for (_, weight), z in zip(row, shifts0)) / total
        complete = F(0)
        for (edge, weight), z in zip(row, shifts0):
            corrected = F(weight, total) * (1 + z - mean)
            positive &= corrected > 0
            for index in edge:
                values[index] += corrected
            complete += corrected
        check(complete == 1)
    check(values == target)
    return positive


def main():
    print("direct constructions, failures with fixed choices", examples())
    print("two-switch coefficient pairs", switches())
    data = [
        (0, {0, 1, 10}, [6, 5, 5, 4, 3, 12], [6, 5, 1, 3, 2, 4]),
        (3, {0, 1, 3, 4, 9, 11}, [5, 12, 10, 8, 5, 9], [5, 3, 1, 4, 2, 6]),
        (6, {0, 1, 2, 3, 4, 5, 6, 9, 10}, [7, 11, 6, 2, 9, 10], [1, 4, 6, 3, 2, 5]),
    ]
    for case in data:
        check(correction(13, *case))
    print("positive rational corrections", len(data))


if __name__ == "__main__":
    main()
