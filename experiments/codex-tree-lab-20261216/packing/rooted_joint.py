"""Exact finite controls for rooted-joint.md. Python 3.9+."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import prod
from pathlib import Path
from runpy import run_path


def check(ok):
    if not ok:
        raise ArithmeticError("joint pruning test failed")


def load(name):
    return run_path(str(Path(__file__).with_name(name)))


prune = load("rooted_deletions.py")
api = prune["api"]


def original(t):
    adj = api["graph"](t)

    def marked(p, v=0):
        return (p == v, tuple(sorted(marked(p, u) for u in adj[v] if u > v)))

    return max(Counter(marked(p) for p in adj).values())


@lru_cache(None)
def direct(t):
    return (original(t),) + tuple(prune["direct"](t, d) for d in (1, 2, 3))


def root_limit(t):
    """Compute the largest obstructing thresholds by the joint local rules."""
    counts = Counter(t)
    out = [1, 1, 1, 1]
    for v, mult in counts.items():
        out[0] = max(out[0], mult * direct(v)[0])
        for d in (1, 2, 3):
            out[d] = max(out[d], direct(v)[d])
            for u, q in prune["deleted"](v, d):
                if counts[u]:
                    out[d] = max(out[d], q * (counts[u] + 1))
    return out


def obstructions():
    count = 0
    for t in load("rooted.py")["trees"](10):
        t = api["normalize"](t)
        a, b = direct(t), root_limit(t)
        for h in product(range(2, 5), repeat=4):
            check(all(x < y for x, y in zip(a, h)) ==
                  all(x < y for x, y in zip(b, h)))
            count += 1
    print("threshold vectors", count)


def marks():
    r = F(1, 3)
    # Independent geometric counts of the single vertex and chains of sizes 2..4.
    count = 0
    for h in product(range(2, 6), repeat=4):
        cap = max(h)
        direct_mass = F()
        for leaf, *flags in product(range(cap + 1), (0, 1), (0, 1), (0, 1)):
            if leaf < h[0] and all(not f or leaf+1 < h[d]
                                   for d, f in enumerate(flags, 1)):
                continue
            p = r**leaf * (1-r if leaf < cap else 1)
            direct_mass += p * prod(r**(d+1) if f else 1-r**(d+1)
                                    for d, f in enumerate(flags, 1))
        # Alternative inclusion-exclusion over the reached coordinates.
        ie = F()
        for mask in range(1, 16):
            active = [d for d in range(4) if mask >> d & 1]
            needed = max(h[d] - (d > 0) for d in active)
            cost = needed + sum(d + 1 for d in active if d)
            ie += (-1)**(len(active)+1) * r**cost
            if active == [1, 2]:
                check(cost == max(h[1], h[2]) + 4)
        check(ie == direct_mass)
        count += 1
    print("shared-point threshold vectors", count)


if __name__ == "__main__":
    obstructions()
    marks()
