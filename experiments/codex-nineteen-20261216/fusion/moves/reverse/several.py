"""Test the simultaneous branch transfers, sharing only basic graph operations."""
from functools import lru_cache
from itertools import combinations
from math import prod
from pathlib import Path
import runpy


common = runpy.run_path(str(Path(__file__).with_name("check.py")))
choose, edge, half, image, partitions, peel, require, shape = (
    common[t] for t in ("choose", "edge", "half", "image", "partitions",
                       "peel", "require", "shape"))


def arrange(parts, gap, minimum):
    """Choose the first part, then avoid the required proper prefix."""
    for v in sorted(set(parts)):
        if v < minimum:
            continue
        rest = list(parts)
        rest.remove(v)
        if v > gap or sum(parts) == gap:
            return (v,) + tuple(rest)
        if v < gap:
            chosen = choose(tuple(rest), gap-v)
            if chosen is not None:
                return (v,) + chosen
    return None


@lru_cache(None)
def partners(n, r, gaps):
    """Return the other endpoint for each lost edge, in donor order."""
    m = len(gaps)
    slots = [n-r-g-m-(2*(r+g) >= n) for g in gaps]
    edges = {(i, j) for i, j in combinations(range(m), 2) if slots[i]+slots[j] < n-2*m}
    if not edges:
        return ()
    p = 1 + max(i for i, j in edges)
    k = [max(j for i, j in edges if i == t) for t in range(p)] + [p]
    match = k[:p] + [next(i for i in range(p) if k[i+1] <= j < k[i])
                     for j in range(p, k[0])]
    shifted = {(i-1, j-1) for i, j in edges if i}
    require(shifted <= edges and len(match) == k[0], "bad internal shift")
    require({edge(i, j) for i, j in enumerate(match)} == edges-shifted,
            "unmatched boundary")
    return tuple(match)


def allowed(n, r, gaps):
    return n-2*r-gaps[0] >= 1+bool(partners(n, r, gaps))


@lru_cache(None)
def options(n, r, gaps, j, one_only=False):
    g, m = gaps[j-1], n-2*j+2
    d = n-r-g-j+1
    minimum = max(1, 2*(r+g)+1-n)
    total = r+g-j
    choices = []
    match = partners(n, r, gaps)
    later = j <= len(match) and match[j-1] > j-1
    if one_only:
        candidates = [tuple(sorted((g-1, r-j+1), reverse=True)) if later else (total,)]
    else:
        candidates = partitions(total)
    for parts in candidates:
        if j <= len(match) and match[j-1] > j-1:
            # A later partner. Force the last marked label to disappear.
            order = None
            for last in set(parts):
                rest = list(parts)
                rest.remove(last)
                if last >= r-j+1 and rest and rest[0] >= minimum:
                    order = tuple(rest) + (last,)
                    break
        elif j <= len(match) and match[j-1]:
            # An earlier partner other than vertex zero.
            order = parts if len(parts) == 1 else None
        else:
            order = arrange(parts, g, minimum)
        if order is None:
            continue
        require(tuple(sorted(order, reverse=True)) == parts, "bad ordering")
        require(order[0] >= minimum and all(sum(order[:k]) != g
                                           for k in range(1, len(order))), "bad cuts")
        top, lower = peel(m, (d-1,) + order)
        shape(top, m, 0, d, parts)
        # Store one local map per accepted shape.
        s, f, old = 0, list(range(m)), 0
        for length in (d-1,) + order:
            s += length
            z = s + (2*s > m-2)
            f[old] = z
            old = z
        positions = [f.index(i) for i in range(1, m-1)]
        require(image(half(m-2), positions) == lower, "bad local positions")
        choices.append((top, positions))
    require(choices, "no choices")
    return choices


def construction(n, r, gains, other, trial, one_only=False):
    m, s = len(gains), sum(gains)
    gaps = tuple(sum(gains[i:]) for i in range(m))
    x = n-r
    require(1 <= m <= r and sum(other) < r and gaps[-1] > 0, "wrong parameters")
    require(allowed(n, r, gaps), "overlapping rows")
    b = x-1-s-sum(other)
    first, base = peel(n+1, (r, b+s) + other)
    shape(first, n+1, 0, r+1, (b+s,) + other)
    loads = [0]*r
    for i, v in enumerate(other):
        loads[sum(other[i:])] = v
    for i, a in enumerate(gains):
        loads[i] += a
    require(len(trial) == m, "wrong test length")
    pos = list(range(n))
    donors = []
    dropped = []
    for j, k in enumerate(trial, 1):
        donor, lower = options(n, r, gaps, j, one_only)[k]
        old = image(half(len(pos)), pos)
        used = image(donor, pos)
        donors.append(used)
        nxt = [pos[i] for i in lower]
        dropped.append(set(pos) - set(nxt))
        pos = nxt
        require(old-used == image(half(len(pos)), pos), "wrong peel")
    graph = image(half(len(pos)), pos)
    actual = []
    for v in list(range(m)) + [x]:
        actual.append({j for j in range(n) if v != j and edge(v, j) in graph})
    match = partners(n, r, gaps)
    require(actual[0] & set(range(m)) == set(range(1, len(match)+1)), "wrong first row")
    require(actual[-1] == set(range(m, r)), "wrong last row")
    for j, g in enumerate(gaps + (0,)):
        require(len(actual[j]) == r+g-m, "wrong final degree")
        if j < m:
            require(pos.index(j) == n-r-g-m-(2*(r+g) >= n), "wrong final position")
    leaves = set()
    for j, leaf in enumerate(match):
        graph_j = donors[j]
        old = [{i for i in range(n) if v != i and edge(v, i) in graph_j} for v in (x, leaf)]
        require(old[0] == {j} and len(old[1]) == 1, "not a leaf swap")
        z = next(iter(old[1]))
        require(r <= z < x and z not in leaves | actual[0], "invalid extra leaf")
        if leaf:
            require(z in dropped[j], "did not leave the next host")
        leaves.add(z)
        switch = list(range(n))
        switch[x], switch[leaf] = switch[leaf], switch[x]
        donors[j] = image(graph_j, switch)
    cycle = list(range(n))
    cycle[0], cycle[x] = x, m-1
    for i in range(1, m):
        cycle[i] = i-1
    after = image(graph, cycle)
    reverse = list(range(n, 0, -1))
    require(sum(map(len, donors)) == len(set.union(*donors)), "donor collision")
    taken = image(set.union(*donors), reverse)
    moved = image(after, reverse)
    require(not (taken & moved or moved & base or taken & base), "collision")
    rest = set(combinations(range(n+1), 2)) - base - taken - moved
    shape(rest, n+1, 0, r+1, (b,) + tuple(z for z in loads if z))


def trials(n, r, gains):
    # Vary one peeled tree at a time. The product statement is proved by hand.
    m = len(gains)
    gaps = tuple(sum(gains[i:]) for i in range(m))
    factors = [len(options(n, r, gaps, i+1)) for i in range(m)]
    yield factors
    yield [0]*m
    for i, a in enumerate(factors):
        for k in range(1, a):
            row = [0]*m
            row[i] = k
            yield row


def radial(n):
    all_shapes = hits = counts = 0
    examples = []
    for r in range(1, n//2):
        for scaled in partitions(n-r-1):
            if len(scaled) != r+1:
                continue
            all_shapes += 1
            b, a, *tail = scaled
            gains = (a,) + tuple(v-1 for v in tail if v > 1)
            gaps = tuple(sum(gains[i:]) for i in range(len(gains)))
            if not allowed(n, r, gaps):
                continue
            hits += 1
            test = trials(n, r, gains)
            factors = next(test)
            for choice in test:
                construction(n, r, gains, (1,)*(r-1), choice)
                counts += 1
            if n == 18:
                examples.append(("".join(format(v, "X") for v in scaled), factors))
    print(f"Order {n+1}, {hits} of {all_shapes} with at least two hubs, {counts} checks")
    require(all_shapes == hits, "missed radial parameters")
    for item, factors in examples:
        print(item, *factors, "=", prod(factors))


if __name__ == "__main__":
    for size in range(4, 20):
        radial(size)
    other_checks = 0
    for size in range(6, 15):
        for r in range(1, size//2):
            for total in range(1, size-2*r):
                for parts in partitions(total):
                    for gains in (parts, tuple(reversed(parts))):
                        gaps = tuple(sum(gains[i:]) for i in range(len(gains)))
                        if len(gains) > r or not allowed(size, r, gaps):
                            continue
                        for c in range(r):
                            for extra in partitions(c):
                                construction(size, r, gains, extra, [0]*len(gains))
                                other_checks += 1
    print("Further parameter checks", other_checks)
    for number in range(6, 23):
        for load in (2, 3, 5):
            size = number * (load+1)
            gains = (load,) + (load-1,)*(number-2)
            options.cache_clear()
            construction(size, number-1, gains, (1,)*(number-2), [0]*(number-1), True)
    print("Checked 51 equal-load examples")
