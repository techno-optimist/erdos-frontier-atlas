"""Finite controls for rooted-orbits.md. Python 3.9+ with rooted.py nearby."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import factorial, prod
from pathlib import Path
from runpy import run_path


def check(ok):
    if not ok:
        raise ArithmeticError("orbit test failed")


@lru_cache(None)
def normalize(tree):
    return tuple(sorted(normalize(branch) for branch in tree))


@lru_cache(None)
def order(tree):
    return 1 + sum(order(branch) for branch in tree)


@lru_cache(None)
def automorphisms(tree):
    return (prod(factorial(m) for m in Counter(tree).values())
            * prod(automorphisms(branch) for branch in tree))


def graph(tree):
    adj = {}

    def visit(t):
        v = len(adj)
        adj[v] = set()
        for child in t:
            w = visit(child)
            adj[v].add(w)
            adj[w].add(v)
        return v
    visit(tree)
    return adj


def shape(adj, v, parent=None):
    return tuple(sorted(shape(adj, w, v) for w in adj[v] if w != parent))


def factorization(adj, p):
    """Independent orbit count by center and repeated child types."""
    live = set(adj)
    while len(live) > 2:
        live -= {u for u in live if len(live & adj[u]) <= 1}
    root = min(live)
    above = {root: None}
    queue = [root]
    for v in queue:
        for u in adj[v] - set(above):
            above[u] = v
            queue.append(u)
    path = [p]
    while path[-1] != root:
        path.append(above[path[-1]])

    result = []
    if len(live) == 2:
        v = max(live)
        result.append(2 if shape(adj, root, v) == shape(adj, v, root) else 1)
        if v in path:
            path.pop()  # the route starts at the nearer central endpoint
        above[path[-1]] = next(iter(live - {path[-1]}))
    for u, v in zip(reversed(path[1:]), reversed(path[:-1])):
        result.append(sum(shape(adj, w, u) == shape(adj, v, u)
                          for w in adj[u] if w != above[u]))
    return result


def statistics(adj, d):
    """Compare every legal deletion, including no deletion at every vertex."""
    maximum = count = 0
    for p in adj:
        # Grow a candidate path from each possible tip back toward the tree.
        tip, path = p, set()
        for _ in range(d):
            if len(adj[tip] - path) != 1:
                break
            path.add(tip)
            tip, = adj[tip] - path
        else:
            remaining = {v: adj[v] - path for v in adj if v not in path}
            direct = sum(shape(remaining, tip) == shape(remaining, v)
                         for v in remaining)
            check(prod(factorization(remaining, tip)) == direct)
            maximum = max(maximum, direct)
            count += 1
    return maximum, count


def avoidance(limit, pattern, labeled):
    """Coefficients of Y = z exp(Y+B) - z**s/a(P), with exact rationals."""
    m = order(pattern)
    excluded = Fraction(1, automorphisms(pattern) if labeled else 1)
    a = [Fraction(1)]  # exponential
    y, b = [0], [0]
    for k in range(1, limit + 1):
        y.append(a[k - 1] - (excluded if k == m else 0))
        b.append(k * y[k] if labeled else
                 sum(d * y[d] for d in range(1, k + 1) if k % d == 0))
        a.append(sum(b[j] * a[k-j] for j in range(1, k + 1)) / k)
    return y


def avoids(tree, pattern):
    return tree != pattern and all(avoids(t, pattern) for t in tree)


def patterns():
    for levels in ((4,), (3,), (2, 2)):
        t = ()
        for b in reversed(levels):
            t = (t,) * b
        for d in range(3):
            arm = ()
            for _ in range(d):
                arm = (arm,)

            def grow(r):
                return (grow(r[0]),) + r[1:] if r else arm
            p = normalize(grow(t))
            check(order(p) == order(t) + d)
            check(automorphisms(p) * (prod(levels) if d else 1)
                  == automorphisms(t))
            adj = graph(p)
            check(statistics(adj, d)[0] >= prod(levels))
            yield p


def main():
    limit = 11
    tools = run_path(str(Path(__file__).with_name("rooted.py")))
    rooted = [normalize(t) for t in tools["trees"](limit)]
    check(len(set(rooted)) == len(rooted))
    free = {}
    rooted_total, free_total = Counter(), Counter()
    for t in rooted:
        n = order(t)
        rooted_total[n] += factorial(n) // automorphisms(t)
        adj = graph(t)
        shapes = Counter(shape(adj, p) for p in adj)
        key = min(shapes)
        if key not in free:
            free[key] = adj
            group_order = automorphisms(t) * shapes[t]
            free_total[n] += factorial(n) // group_order
    check([rooted_total[n] for n in range(1, limit + 1)] ==
          [n ** (n - 1) for n in range(1, limit + 1)])
    check(all(rooted_total[n] == n * free_total[n] for n in rooted_total))
    profiles, trials = Counter(), 0
    for adj in free.values():
        profile = []
        for d in range(3):
            largest, count = statistics(adj, d)
            trials += count
            profile.append(largest)
        profiles[tuple(profile)] += 1
    print("rooted", len(rooted), "free", len(free), "routes", trials)
    print("distinct triples (H0,H1,H2)", len(profiles))
    coefficients = 0
    for p in patterns():
        for labeled in (True, False):
            direct = [Fraction(0)] * (limit + 1)
            for t in rooted:
                if avoids(t, p):
                    direct[order(t)] += Fraction(1, automorphisms(t) if labeled else 1)
            check(avoidance(limit, p, labeled) == direct)
            coefficients += limit
    print("pattern coefficients", coefficients)


if __name__ == "__main__":
    main()
