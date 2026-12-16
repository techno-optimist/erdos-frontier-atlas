"""Small exact tests for rooted-window.md. Python 3.9+."""

from collections import Counter
from itertools import product
from math import prod
from pathlib import Path
from runpy import run_path


def check(ok):
    if not ok:
        raise ArithmeticError("window test failed")


def load(name):
    return run_path(str(Path(__file__).with_name(name)))


spokes = load("rooted_spokes.py")


def blocks(profile, order):
    """profile[i] is (H_1,H_2) at order n-i. order is a tiling by 1s and 2s."""
    result = []
    i = 0
    for d in order:
        p = profile[i][d-1]
        result.append((p,) if d == 1 else (p, i+1))
        i += d
    return result


def fits(sizes, t):
    return sum(len(row) if sum(row) <= t else int(min(row) <= t)
               for row in sizes)


def passes(sizes):
    return all(row[0] > 0 for row in sizes) and spokes["robust"](sizes)


def upper():
    checks = 0
    for k in range(2, 13):
        for t in range(1, k):
            for ell in range(t):
                profile = [(t, t-i-1 if i < ell else t) for i in range(k)]
                for order in spokes["tilings"](k):
                    sizes = blocks(profile, order)
                    check(2 * fits(sizes, t) >= k + ell)
                    if k + ell > 2*t:
                        check(not passes(sizes))
                    checks += 1
    print("upper tests", checks)


def lower():
    trials = certified = 0
    for k in range(1, 10):
        m, h = k//2, (k+1)//2
        for sizes in product(range(1, k+1), repeat=h):
            instances = [(sizes[j], 2*j + 1) for j in range(m)]
            if k % 2:
                instances.append((sizes[-1],))
            limits = []
            for t in range(k):
                left = sum(p+q <= t for p, q in instances[:m])
                right = sum(min(p, q) > t for p, q in instances[:m])
                missing = int(k % 2 and sizes[-1] > t)
                check(fits(instances, t) == h + left - right - missing)
                if t >= min(sizes):
                    limits.append((t, left, right))
                else:
                    check(fits(instances, t) <= t)
            for T in range(h, k+1):
                if all(L <= t-h+2*max(0, T-t) and R >= 2*max(0, T-t)
                       for t, L, R in limits):
                    certified += 1
                    check(passes(instances))
                    break
            trials += 1
    print("pairs-first tests", trials, "certified by (5)", certified)


def tree_counts():
    api = load("rooted_orbits.py")
    seen = set()
    counts = {n: Counter() for n in range(1, 11)}
    for tree in load("rooted.py")["trees"](10):
        adj = api["graph"](tree)
        name = min(api["shape"](adj, v) for v in adj)
        if name not in seen:
            seen.add(name)
            values = tuple(api["statistics"](adj, d)[0] for d in (1, 2))
            counts[len(adj)][values] += 1
    check([sum(c.values()) for c in counts.values()] ==
          [1, 1, 1, 2, 3, 6, 11, 23, 47, 106])
    return counts


def samples():
    counts = tree_counts()
    print("n, k, pairs-first, adaptable, total")
    for n, k in ((8, 2), (8, 3), (9, 4), (9, 5), (10, 2), (10, 3), (10, 4)):
        rows = [counts[n-i] for i in range(k)]
        orders = list(spokes["tilings"](k))
        first = (2,) * (k//2) + (1,) * (k % 2)
        direct = adaptive = total = 0
        for profile in product(*rows):
            weight = prod(row[p] for row, p in zip(rows, profile))
            one = passes(blocks(profile, first))
            any_order = any(passes(blocks(profile, order)) for order in orders)
            check(not one or any_order)
            direct += weight * int(one)
            adaptive += weight * int(any_order)
            total += weight
        check(total == prod(sum(row.values()) for row in rows))
        print(n, k, direct, adaptive, total)


if __name__ == "__main__":
    upper()
    lower()
    samples()
