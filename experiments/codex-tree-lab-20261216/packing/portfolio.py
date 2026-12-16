"""Finite controls for portfolio.md, using Python 3.9+ standard library."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, isqrt


def check(ok):
    if not ok:
        raise ArithmeticError("portfolio check failed")


def step_class(p, residue):
    return min(residue % p, (-residue) % p)


def switches():
    # A complete (rather than sparse) triple system at s=5, r=1.
    p = 20011
    check(all(p % j for j in range(2, isqrt(p) + 1)))
    U, Y, V = range(1, 6), range(6, 13), range(13, 21)
    C, D = range(1, 6), range(6, 11)
    labels = set(U) | set(Y) | set(V)
    steps = {i: i for i in (*C, *D)}
    occupied = set(steps.values())
    triples = {}

    def position(i, a, b):
        # Coefficients t_i=i. Orient each edge with the actual signed step.
        if (b - a - i * steps[i]) % p:
            a, b = b, a
        check((b - a - i * steps[i]) % p == 0)
        return i, a, b

    def allocate(u, v, i):
        a = i * steps[i] % p
        if step_class(p, v - u) == step_class(p, a):
            return (), (position(i, u, v),)
        j, k = len(steps) + 1, len(steps) + 2
        for d in range(1, p):
            e = ((v - u - a) * pow(2, -1, p) - d) % p
            g = step_class(p, d * pow(j, -1, p))
            h = step_class(p, e * pow(k, -1, p))
            if not e or g == h or g in occupied or h in occupied:
                continue
            x, y = (u + d) % p, (u + 2 * d) % p
            z, w = (y + a) % p, (v - e) % p
            new = {x, y, z, w}
            if len(new) != 4 or 0 in new or new & labels:
                continue
            steps[j], steps[k] = g, h
            labels.update(new)
            occupied.update((g, h))
            return ((position(j, x, y), position(k, z, w)),
                    (position(j, u, x), position(i, y, z), position(k, w, v)))
        raise ArithmeticError("no private steps")

    for key in product((*U, *Y), V, (*C, *D)):
        triples[key] = allocate(*key)
    check(len(steps) == len(occupied) == len(labels) // 2)
    examples = 0
    for du in combinations(U, 4):
        for dc in combinations(C, 2):
            active = set(zip(sorted((set(U) | set(Y)) - set(du)), V,
                             sorted((set(C) | set(D)) - set(dc))))
            unused_labels, unused_rows = labels - set(du), set(steps) - set(dc)
            for key, modes in triples.items():
                for row, x, y in modes[key in active]:
                    unused_rows.remove(row)
                    unused_labels.remove(x)
                    unused_labels.remove(y)
            check(not unused_labels and not unused_rows)
            examples += 1
    return len(triples), len(steps), examples


def solve(matrix):
    # Last column of the augmented matrix is the right hand side.
    n = len(matrix)
    for j in range(n):
        k = next(t for t in range(j, n) if matrix[t][j])
        matrix[j], matrix[k] = matrix[k], matrix[j]
        pivot = matrix[j][j]
        matrix[j] = [v / pivot for v in matrix[j]]
        for t in range(n):
            if t != j:
                ratio = matrix[t][j]
                matrix[t] = [a - ratio * b for a, b in zip(matrix[t], matrix[j])]
    return [row[-1] for row in matrix]


def balance(p, remove):
    labels = range(1 + 2 * remove, p)
    rows = range(1, len(labels) // 2 + 1)
    edges = {i: [(x, (x + i) % p) for x in labels if (x + i) % p in labels]
             for i in rows}
    n = {i: len(edges[i]) for i in rows}
    P = {(x, i): F(sum(x in e for e in edges[i]), n[i]) for x in labels for i in rows}
    load = {x: sum(P[x, i] for i in rows) for x in labels}

    def entry(x, y):
        m = sum(F(1, n[i]) for i in rows if step_class(p, x - y) == i)
        return (load[x] if x == y else 0) + m - sum(P[x, i] * P[y, i] for i in rows)

    matrix = [[entry(x, y) for y in labels] + [1 - load[x]] for x in labels]
    check(all(sum(row[:-1]) == 0 for row in matrix))
    matrix[-1] = [F(1)] * len(labels) + [F(0)]
    f = dict(zip(labels, solve(matrix)))
    values = Counter()
    for i in rows:
        correction = sum(P[x, i] * f[x] for x in labels)
        total = 0
        for x, y in edges[i]:
            w = (1 + f[x] + f[y] - correction) / n[i]
            check(w > 0)
            values[x] += w
            values[y] += w
            total += w
        check(total == 1)
    check(all(values[x] == 1 for x in labels))
    return sum(n.values())


def cycle_count(arrows):
    done = set()
    cycles = 0
    for x in arrows:
        seen = set()
        while x in arrows and x not in done and x not in seen:
            seen.add(x)
            x = arrows[x]
        if x in seen:
            cycles += 1
        done.update(seen)
    return cycles


def placements(p):
    # For each oriented success, compute exactly the cycle upper bound
    # and compare it with actual successes on this same sample point.
    h = p // 2
    rows = range(1, h + 1)
    cases = successes = 0
    union = set()
    for steps in permutations(rows):
        moves = {}
        for i, step in zip(rows, steps):
            for start in range(p):
                path = [(start + step * j) % p for j in range(p + 1)]
                options = []
                for a, b in product(range(i + 1), range(p - i + 1)):
                    ends = a in (0, i) and b in (0, p - i)
                    if ends and (a or b):
                        continue
                    x, y = path[a], path[i + b]
                    check(x != y and (y - x) % p == (i - a + b) * step % p)
                    arrows = {} if ends else {x: path[i - a], y: path[p - b]}
                    arrows = {u: v for u, v in arrows.items() if u != v}
                    orbit = min(a, i - a), min(b, p - i - b)
                    options.append(((1 << x) | (1 << y), orbit, arrows))
                moves[i, start] = options
        for starts in product(range(p), repeat=h):
            counts, bound = Counter(), {}

            def branch(i, used, profile, graph):
                if i > h:
                    counts[profile] += 1
                    q = cycle_count(graph)
                    bound[profile] = min(bound.get(profile, p), q)
                    return
                for mask, orbit, arrows in moves[i, starts[i - 1]]:
                    if not mask & used:
                        branch(i + 1, used | mask, profile + orbit, {**graph, **arrows})

            branch(1, 0, (), {})
            check(all(v <= (p + 1) * (1 << bound[k]) for k, v in counts.items()))
            union.update(counts)
            cases += 1
            successes += sum(counts.values())
    check(len(union) == factorial(h) * factorial(h + 1))
    return cases, len(union), successes


def rates():
    # e < sum through degree 12 plus a geometric bound on its tail.
    e = sum(F(1, factorial(j)) for j in range(13)) + F(1, 12 * factorial(12))
    ceiling = F(232, 100) ** 1000
    check(e ** 1000 / 2 ** 229 < ceiling)
    check((e / (F(4, 5) * F(229, 1000))) ** 229 * F(156, 100) ** 500 < ceiling)


if __name__ == "__main__":
    rates()
    print("both rates below log(2.32)")
    print("triples, rows, deletion patterns", switches())
    print("edges balanced", sum(balance(p, remove) for p in (11, 13, 17, 19)
                                for remove in (0, 1)))
    for prime in (3, 5, 7):
        print(prime, "draws, profiles, successes", placements(prime))
