"""Finite checks for entropy.md. Run with Python 3.9+ without -O."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod

if not __debug__:
    raise RuntimeError("These controls need Python assertions. Run without -O.")


def independent_sets(n, edges):
    neighbors = [0] * n
    for u, v in edges:
        neighbors[u] |= 1 << v
        neighbors[v] |= 1 << u
    choices = [0]
    for v in range(n):
        choices += [m | (1 << v) for m in choices if not m & neighbors[v]]
    return choices


def slots(n, edges):
    """Each entry is a singleton or a matched pair, encoded by a bit mask."""
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    todo = set(range(n))
    groups = []
    while todo:
        u = min(todo, key=lambda x: len(adj[x] & todo))
        g = {u} | (adj[u] & todo)
        assert 1 <= len(g) <= 2
        groups.append(sum(1 << i for i in g))
        todo -= g
    return groups


def root_count(d, j):
    t = 1
    for _ in range(j):
        t = 1 + t**d
    return t


def check_forest(n, edges):
    groups = slots(n, edges)
    a = len(groups)
    slot = {v: i for i, g in enumerate(groups) for v in range(n) if g >> v & 1}
    choices = independent_sets(n, edges)
    full = [m for m in choices if all(m & g for g in groups)]
    assert full
    d = max(2, max(sum(v in e for e in edges) for v in range(n)) - 1)
    arrows = {}
    for ref in full:
        pred = [set() for _ in groups]
        for u, v in edges:
            if slot[u] == slot[v]:
                continue
            if ref >> u & 1:
                pred[slot[v]].add(slot[u])
            if ref >> v & 1:
                pred[slot[u]].add(slot[v])
        arrows[ref] = pred

    counts = Counter()
    capacities = {}
    ties = 0
    for m in choices:
        ref = max(full, key=lambda i: bin(m & i).count("1"))
        vacant = frozenset(i for i, g in enumerate(groups) if not g & m)
        changed = {i for i, g in enumerate(groups) if g & m and not g & m & ref}
        pred = arrows[ref]
        assert all(pred[v] and pred[v] <= changed | vacant for v in changed)

        seen = set(vacant)
        children = [[] for _ in groups]
        while True:
            layer = {i for i in range(a) if i not in seen and pred[i] & seen}
            if not layer:
                break
            for i in layer:
                assert groups[i] & (groups[i] - 1)
                u = min(pred[i] & seen)
                ties += len(pred[i] & seen) > 1
                children[u].append(i)
                if i in changed:
                    assert u in changed | vacant
            seen.update(layer)
        assert changed <= seen
        assert all(len(children[i]) <= d + (i in vacant) for i in seen)
        out = 0
        for i, g in enumerate(groups):
            if i not in vacant:
                out |= (g ^ (g & ref)) if i in changed else g & ref
        assert out == m

        def branches(u):
            parts = [branches(v) for v in children[u]]
            return 1 + sum(s for s, _ in parts), prod(1 + t for _, t in parts)

        key = ref, vacant
        counts[key] += 1
        if key not in capacities:
            parts = [branches(v) for u in vacant for v in children[u]]
            assert sum(s for s, _ in parts) <= n - a
            # On these small examples the m=3 lower bound in (6) suffices.
            for s, t in parts:
                assert (1 + t)**(d**3) <= root_count(d, 3)**((d - 1) * s + 1)
            capacities[key] = prod(1 + t for _, t in parts)
        assert counts[key] <= capacities[key]
    return len(choices), ties


def repair():
    forests = sets = ties = 0
    for n in range(1, 8):
        for parents in product(*(range(-1, i) for i in range(n))):
            edges = [(u, v) for v, u in enumerate(parents) if u >= 0]
            count, multiple = check_forest(n, edges)
            forests += 1
            sets += count
            ties += multiple
    assert ties
    # On P4, {0,3} as an arbitrary reference for {1} leaves no arrow
    # from the vacancy at slot {2,3}. The nearest maximum is {1,3}.
    choices = independent_sets(4, [(0, 1), (1, 2), (2, 3)])
    assert {0b0010, 0b1001, 0b1010}.issubset(choices)
    assert 0b1001 & 0b0110 == 0 and 0b0010 & 0b1010
    print(f"repair: {forests} parent arrays, {sets} independent sets,"
          f" {ties} shortest-path ties")


def subdivisions():
    total = 0
    for d in range(2, 9):
        for n in range(3, 10):
            parent = {v: (v - 1) // d for v in range(1, n)}
            leaves = sorted(set(parent) - set(parent.values()))
            edges = [(i, n - 1 + v) for v, u in parent.items() for i in (u, v)]
            marks = sum(1 << (n - 1 + v) for v in leaves[:2])
            choices = independent_sets(2 * n - 1, edges)
            full = [i for i in choices if bin(i).count("1") >= n]
            assert full == [(1 << n) - 1]
            near = {i for i in choices if not i & marks and bin(i).count("1") == n - 1}
            rooted = [
                mask for mask in range(1, 1 << n, 2)
                if all(not mask >> v & 1 or mask >> u & 1 for v, u in parent.items())
            ]
            hits = Counter()
            for mask in rooted:
                kept = mask & ~sum(1 << v for v in leaves[:2])
                chosen = ((1 << n) - 1) ^ kept
                chosen |= (kept >> 1) << n
                assert chosen in near
                hits[chosen] += 1
            assert max(hits.values()) <= 4
            assert len(rooted) <= 4 * len(near)
            total += 1
    print(f"subdivisions: {total} orders and degree caps with two marked edges")


def terminals():
    def join(copies):
        # Pairs (size, multiplicity) for the best vacant and occupied sets.
        def total(terms):
            return sum(s for s, _ in terms), prod(t for _, t in terms)

        def either(a, b):
            return (a if a[0] > b[0] else b if b[0] > a[0]
                    else (a[0], a[1] + b[1]))

        n = 1 + sum(s for s, _, _ in copies)
        off = total([either(a, b) for _, a, b in copies])
        on = total([(1, 1)] + [a for _, a, _ in copies])
        return n, off, on

    checks = 0
    for d in range(2, 8):
        tree = join([join([])])
        for j in range(5):
            n, off, on = tree
            assert n == 2 * (d**(j + 1) - 1) // (d - 1)
            assert 2 * off[0] == 2 * on[0] == n
            assert on[1] + off[1] == root_count(d, j + 1) * off[1]
            checks += 1
            tree = join([join([tree] * d)])
    print(f"terminals: {checks} degree and height pairs")


def binary_constant():
    def log_bounds(y):
        x = (y - 1) / (y + 1)
        assert 0 <= x <= Q(1, 3)
        m = 17
        a = sum(2 * x**j / j for j in range(1, 2*m, 2))
        return a, a + 2 * x**(2*m + 1) / ((2*m + 1) * (1 - x*x))

    t = root_count(2, 5)
    assert t == 458330
    l, u = log_bounds(Q(2))
    a, b = log_bounds(Q(t, 2**18))
    lo = (18*l + a) / 32
    hi = (18*u + b + Q(1, t*t)) / 32
    assert Q("0.4073545227394") < lo < hi < Q("0.4073545227396")
    print("binary: 0.4073545227394 < h_2 < 0.4073545227396")


if __name__ == "__main__":
    repair()
    subdivisions()
    terminals()
    binary_constant()
