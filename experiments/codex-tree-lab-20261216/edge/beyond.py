"""Exhaustive checks of energy ranges and conditioning, without floating point.

Use the exact variance atom d_v as the test weight. The combinatorial
decompositions hold for arbitrary nonnegative weights. In the proof d_v
and U_v^2 differ by factors bounded above and below.
"""
from fractions import Fraction as Q
from itertools import product
import json


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def test(parent, activity):
    n = len(parent)
    vertices = range(n)
    children = [[j for j in vertices if parent[j] == i] for i in vertices]
    descendants = [1 << i for i in vertices]
    d = [Q(0)]*n
    vacancy = [Q(0)]*n
    difference = [Q(0)]*n
    subtree = [Q(0)]*n
    for v in reversed(vertices):
        odds = Q(activity)
        gap = Q(1)
        for w in children[v]:
            odds *= vacancy[w]
            gap -= (1-vacancy[w])*difference[w]
            descendants[v] |= descendants[w]
        vacancy[v] = 1/(1+odds)
        difference[v] = gap
        d[v] = vacancy[v]*(1-vacancy[v])*gap*gap
        subtree[v] = d[v] + sum(subtree[w] for w in children[v])

    # All independent sets and their exact weights.
    states = []
    for mask in range(1 << n):
        if any((mask >> v) & 1 and p >= 0 and (mask >> p) & 1
               for v, p in enumerate(parent)):
            continue
        size = bin(mask).count('1')
        states.append((mask, size, activity**size))

    # Including each positive cutoff covers its right-hand interval.
    levels = {q for value in subtree for q in (value, value/2) if q}
    levels.add(min(levels)/2)
    totals = [0, 0, 0, 0]
    for m in levels:
        totals[0] += 1
        slab = {v for v in vertices if m < subtree[v] <= 2*m}
        side = {w for v in slab for w in children[v] if w not in slab}
        check(all(sum(w in slab for w in children[v]) <= 1 for v in slab),
              'slab not a union of paths')
        covered = 0
        for w in side:
            check(subtree[w] <= m and not (covered & descendants[w]),
                  'outside child subtrees')
            covered |= descendants[w]
        small_sum = sum(d[v] for v in vertices if subtree[v] <= m)
        check(sum(subtree[w] for w in side) <= small_sum, 'outside weight')

        high = sum(1 << v for v in vertices if subtree[v] > m)
        if not high:
            roots = [v for v in vertices if parent[v] < 0]
        else:
            roots = [v for v in vertices if subtree[v] <= m and
                     (parent[v] < 0 or subtree[parent[v]] > m)]
        check(small_sum == sum(subtree[v] for v in roots), 'remaining weight')
        groups = {}
        for mask, size, weight in states:
            row = groups.setdefault(mask & high, [0, 0, 0])
            row[0] += weight
            row[1] += weight*size
            row[2] += weight*size*size

        for fixed, (z, first, second) in groups.items():
            totals[1] += 1
            observed = Q(z*second-first*first, z*z)
            occupied = [Q(0)]*n
            predicted = lost = Q(0)
            for v in vertices:
                p = parent[v]
                if (high >> v) & 1:
                    occupied[v] = Q((fixed >> v) & 1)
                    continue
                available = 1 if p < 0 else 1-occupied[p]
                occupied[v] = available*(1-vacancy[v])
                predicted += available*d[v]
                if p >= 0 and (fixed >> p) & 1:
                    check(v in roots, 'forced interior')
                    lost += d[v]
            check(predicted == observed, 'conditional variance')
            check((small_sum-lost)/(1+activity) <= observed <= small_sum-lost,
                  'residual comparison')
            # Negative control. Treating a forced root as freely drawn
            # inserts its full local variance contribution.
            if lost:
                totals[2] += 1
                check(predicted+lost != observed, 'damaged variance formula')
                if small_sum/(1+activity) > observed:
                    totals[3] += 1
    return totals


if __name__ == '__main__':
    counts = [0]*4
    arrays = 0
    for n in range(1, 6):
        for parent in product(*(range(-1, v) for v in range(n))):
            arrays += 1
            for activity in (15, 16, 19):
                counts = [a+b for a, b in zip(counts, test(parent, activity))]
    check(counts[3] > 0, 'empty negative control')
    print(json.dumps(dict(parent_arrays=arrays, thresholds=counts[0],
                          assignments=counts[1], missing_loss_rejections=counts[2],
                          invalid_lower_bounds=counts[3])))
