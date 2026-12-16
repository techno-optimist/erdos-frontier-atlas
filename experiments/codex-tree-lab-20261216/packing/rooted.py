"""Construct the rooted packing in rooted.md. Run python3 -IB rooted.py."""

from itertools import combinations, product
from collections import Counter


def check(test):
    if not test:
        raise ArithmeticError("rooted construction failed")


def construct(parent, leaf):
    """T_n has parent[v] < v for v > 0, with parent[0] = 0.
    leaf lists the orders of smaller stars rooted at leaves, including 2.
    Vertices and positions here are zero-based. n >= 3.
    Return the order, a root label per tree, and the branch of the proof.
    """
    n = len(parent)
    check(n >= 3 and 2 in leaf and parent[0] == 0)
    check(all(0 <= parent[v] < v for v in range(1, n)))
    free = [0, 1] + sorted(leaf)
    check(free[-1] < n and free[2] == 2)
    branch = [[] for _ in parent]
    owner = [0] * n
    for v in range(1, n):
        owner[v] = v if parent[v] == 0 else owner[parent[v]]
        branch[owner[v]].append(v)
    groups = sorted((b for b in branch if b), key=len, reverse=True)
    M = n - 1 - len(groups[0])
    q = len(free) - 1
    order = [None] * n
    if q <= 2 * M + 1:
        case = "balanced"
        order[0] = 0
        h = (q + 1) // 2
        places = free[1::2] + free[2::2]
        colors = [i for i, g in enumerate(groups) for _ in g[:h]]
        for j, i in zip(places, colors):
            order[j] = i
        left = [len(g) for g in groups]
        for j in free[1:]:
            left[order[j]] -= 1
        extra = iter(i for i, size in enumerate(left) for _ in range(size))
        streams = [iter(g) for g in groups]
        for j in range(1, n):
            i = next(extra) if order[j] is None else order[j]
            order[j] = next(streams[i])
    else:
        case = "dominant" if M else "leaf"
        order[free[q - 2 * M]] = 0
        rest = iter(v for g in groups[1:] for v in g)
        for j in free[q - 2 * M + 1::2]:
            order[j] = next(rest)
        stream = iter(groups[0])
        for j in range(n):
            if order[j] is None:
                order[j] = next(stream)

    root = {n: 0}
    used = {0}
    edges = {frozenset((v, parent[v])) for v in range(1, n)}
    for i in range(2, n):
        v = order[i]
        if i in leaf:
            options = [u for u in order[:i]
                       if u not in used and frozenset((u, v)) not in edges]
            check(options)
            root[i] = options[0]
        else:
            root[i] = v
        used.add(root[i])
    root[1], = set(order) - used
    return order, root, case


def verify(parent, leaf, order, root):
    """Read the stars from the complement of T_n. Check all edges and roots."""
    n = len(parent)
    check(sorted(order) == sorted(root.values()) == list(range(n)))
    check(sorted(root) == list(range(1, n + 1)) and root[n] == 0)
    remaining = {frozenset(e) for e in combinations(range(n), 2)}
    for v in range(1, n):
        remaining.remove(frozenset((v, parent[v])))
    for i in range(n - 1, 1, -1):
        center = order[i]
        star = {e for e in remaining if center in e}
        check(len(star) == i - 1)
        if i in leaf:
            check(frozenset((center, root[i])) in star)
        else:
            check(center == root[i])
        remaining.difference_update(star)
    check(not remaining)


def trees(limit):
    """All unlabeled rooted trees by unordered multisets of child trees."""
    library = []

    def combine(size, lower):
        if not size:
            yield ()
            return
        for i in range(lower, len(library)):
            k, tree = library[i]
            if k > size:
                return
            for tail in combine(size - k, i):
                yield (tree,) + tail

    for n in range(1, limit + 1):
        layer = list(combine(n - 1, 0))
        for t in layer:
            yield t
            library.append((n, t))


def encode(tree):
    parent = []

    def add(t, up):
        here = len(parent)
        parent.append(up)
        for s in t:
            add(s, here)

    add(tree, 0)
    return parent


def main():
    shapes, cases = Counter(), Counter()
    for t in trees(9):
        parent = encode(t)
        n = len(parent)
        shapes[n] += 1
        if n < 3:
            continue
        for bits in product((0, 1), repeat=n - 3):
            leaf = {2} | {i for i in range(3, n) if bits[i - 3]}
            order, root, case = construct(parent, leaf)
            verify(parent, leaf, order, root)
            cases[case] += 1
    check(list(shapes.values()) == [1, 1, 2, 4, 9, 20, 48, 115, 286])
    print("rooted shapes by order", list(shapes.values()))
    print("placements", dict(cases), "total", sum(cases.values()))


if __name__ == "__main__":
    main()
