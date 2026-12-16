#!/usr/bin/env python3
"""Count the two-copy construction in multi.md. No databases or dependencies."""
from collections import Counter
from itertools import product


def require(ok, *context):
    if not ok:
        raise AssertionError(context)


def rooted_nine():
    # Decompose a rooted tree into its sorted multiset of child trees.
    catalog = {}

    def make(order, least="", children=""):
        if order == 1:
            yield "(" + children + ")"
        for i in range(1, order):
            for branch in catalog[i]:
                if branch >= least:
                    yield from make(order-i, branch, children+branch)

    for size in range(1, 10):
        catalog[size] = tuple(make(size))
        require(len(catalog[size]) == len(set(catalog[size])))
    require(tuple(map(len, catalog.values())) == (1, 1, 2, 4, 9, 20, 48, 115, 286))
    for code in catalog[9]:
        parent, stack = [], []
        for c in code:
            if c == "(":
                parent.append(stack[-1] if stack else -1)
                stack.append(len(parent)-1)
            else:
                stack.pop()
        yield parent


def markings(parent):
    # Use labels 0..8 in the first half and 9..17 in its reflection.
    # Bit i-1 selects the edge from i to its parent in exactly one half.
    for mask in range(1, 256):
        group = {}
        chosen = []
        count = 0
        for i in range(1, 9):
            if mask & (1 << (i-1)):
                p = parent[i]
                if p not in group:
                    group[p] = count
                    count += 1
                group[i] = group[p]
                chosen.append(i)
        # One independent choice of half per selected component.
        for root in range(9):
            if root in group:
                continue
            for sides in product((0, 1), repeat=count):
                yield root, tuple((i, sides[group[i]]) for i in chosen)


def decoration(parent, root, selection):
    # Eliminate repetitions only when the rooted, edge-colored half
    # (including the choice of free root) is isomorphic.
    colors = ["0"] * 9
    for i, side in selection:
        colors[i] = str(side+1)
    children = [[] for _ in range(9)]
    for i in range(8, 0, -1):
        start = "[" if i == root else "("
        children[parent[i]].append(colors[i] + start + "".join(sorted(children[i])) + ")")
    return (root == 0, "".join(sorted(children[0])))


def free_code(edges, order):
    graph = {}
    for u, v in edges:
        graph.setdefault(u, []).append(v)
        graph.setdefault(v, []).append(u)
    require(len(edges) == order-1 and len(graph) == order)
    # Pruning leaves reaches one or two centers. First check connectivity.
    seen, todo = set(), [next(iter(graph))]
    while todo:
        u = todo.pop()
        if u not in seen:
            seen.add(u)
            todo.extend(graph[u])
    require(len(seen) == order)
    active = set(graph)
    degree = {u: len(graph[u]) for u in graph}
    while len(active) > 2:
        leaves = [u for u in active if degree[u] == 1]
        require(leaves)
        for u in leaves:
            active.remove(u)
            for v in graph[u]:
                degree[v] -= 1

    def encode(u, p):
        return "1" + "".join(sorted(encode(v, u) for v in graph[u] if v != p)) + "0"

    result = min(encode(c, None) for c in active)
    require(len(result) == 2*order)
    return int(result, 2), graph


def build(parent, root, selection):
    small = {(i+9*side, parent[i]+9*side) for i, side in selection}
    whole = {(i+off, parent[i]+off) for off in (0, 9) for i in range(1, 9)}
    whole.add((0, 9))
    large = whole - small
    # Orient the doubled tree away from the free root.
    graph = [[] for _ in range(18)]
    for u, v in whole:
        tag = int((u, v) in small)
        graph[u].append((v, tag))
        graph[v].append((u, tag))
    roots = [{root}, set()]
    stack = [(root, -1, 0)]
    while stack:
        u, p, incoming = stack.pop()
        for v, tag in graph[u]:
            if v != p:
                if tag != incoming:
                    roots[tag].add(u)
                stack.append((v, u, tag))
    active_r = {v for edge in large for v in edge}
    active_t = {v for edge in small for v in edge}
    require(roots[0] <= active_r and roots[1] <= active_t)
    require(roots[0].isdisjoint(roots[1]))
    X = active_r - roots[0]
    free = X - roots[1]
    require(roots[1] <= X and free.isdisjoint(active_t))
    require(free | {(v+9) % 18 for v in free} == set(range(18)))
    # Reserve one usable label p for the leaf reinstated in T18.
    p = min(free)
    R = large | {(18, v) for v in range(18) if v not in X}
    T = small | {(18, v) for v in X if v != p}
    require(R.isdisjoint(T))
    require(R | T | {(18, p)} == whole | {(18, v) for v in range(18)})
    r, G = free_code(R, 19)
    t, H = free_code(T, 17)
    k = len(small)
    require(len(G[18]) == k+1 and len(H[18]) == 16-k and 1 <= k <= 7)
    # The single-surrogate test, allowing every choice of the two centers.
    degrees = {len(neighbors) for neighbors in H.values()}
    single = any(18-len(neighbors) in degrees
                 and any(len(G[v]) == 1 for v in neighbors)
                 for neighbors in G.values())
    branching_core = any(sum(len(G[v]) >= 2 for v in neighbors) >= 3
                         for neighbors in G.values())
    return (r << 34) | t, k + 8*single + 16*branching_core


def census():
    total = unique = 0
    pairs = {}
    for parent in rooted_nine():
        tested = set()
        for root, selection in markings(parent):
            total += 1
            canonical = decoration(parent, root, selection)
            if canonical in tested:
                continue
            tested.add(canonical)
            unique += 1
            code, flags = build(parent, root, selection)
            # The small tree's unique largest degree determines k.
            require(pairs.setdefault(code, flags) == flags)
    print("markings, after symmetry filter:", total, unique)
    require((total, unique) == (812766, 439437))
    rows = []
    for name, reject, demand in (("all", 0, 0), ("single test fails", 8, 0),
                                 ("also branching core", 8, 16)):
        subset = [code for code, flags in pairs.items()
                  if not flags & reject and flags & demand == demand]
        tally = Counter(pairs[c] & 7 for c in subset)
        rs = {c >> 34 for c in subset}
        ts = {c & ((1 << 34)-1) for c in subset}
        print(name, "pairs, R, T17:", len(subset), len(rs), len(ts))
        print("  pairs by selected edges:", [tally[k] for k in range(1, 8)])
        rows.append((len(subset), len(rs), len(ts)))
    require(rows == [(334716, 167824, 285), (276246, 147565, 285),
                     (237969, 128191, 285)], rows)
    print("PASS: two-copy census")


if __name__ == "__main__":
    census()
