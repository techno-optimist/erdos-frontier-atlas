#!/usr/bin/env python3
"""Concrete edge-level checks of the distance-three trades, separate from the bounds."""
from itertools import combinations


def require(ok, *context):
    if not ok:
        raise AssertionError(context)


def edge(u, v):
    require(u != v, u, v)
    return (u, v) if u < v else (v, u)


def relabel(edges, mapping):
    return {edge(mapping.get(u, u), mapping.get(v, v)) for u, v in edges}


def swap(colors, selection, u, v):
    return {k: relabel(tree, {u: v, v: u}) if k in selection else tree
            for k, tree in colors.items()}


def adjacency(edges):
    graph = {}
    for u, v in edges:
        graph.setdefault(u, set()).add(v)
        graph.setdefault(v, set()).add(u)
    return graph


def shape(edges, order):
    """Check the tree and return a canonical unrooted code."""
    graph = adjacency(edges)
    require(len(graph) == order and len(edges) == order - 1, order, edges)
    stack, seen = [next(iter(graph))], set()
    while stack:
        v = stack.pop()
        if v not in seen:
            seen.add(v)
            stack.extend(graph[v])
    require(len(seen) == order, edges)

    def rooted(v, parent):
        return tuple(sorted(rooted(u, v) for u in graph[v] if u != parent))

    return min(rooted(v, None) for v in graph)


def fixture():
    # On labels 1 through 9. Each pair of digits is one edge.
    small = [
        "12",
        "13 23",
        "24 34 35",
        "14 45 56 59",
        "16 26 27 18 58",
        "36 46 57 67 78 79",
        "15 17 47 28 38 48 68",
        "25 37 19 29 39 49 69 89",
    ]
    colors = {k: {edge(int(e[0]), int(e[1])) for e in row.split()}
              for k, row in enumerate(small, 2)}
    for k in range(10, 19):
        colors[k] = {edge(k, i) for i in range(1, k)}
    return colors


ORIGINAL = fixture()
OLD_SHAPE = {k: shape(tree, k) for k, tree in ORIGINAL.items()}
OWNER = {e: k for k, tree in ORIGINAL.items() for e in tree}
require(set(OWNER) == set(combinations(range(1, 19), 2)))
ALL = set(combinations(range(19), 2))


def color(u, v):
    return OWNER[edge(u, v)]


def degree(v, k):
    return sum(v in e for e in ORIGINAL[k])


def leftover(colors):
    free = set(ALL)
    require(colors.keys() == ORIGINAL.keys())
    for k, tree in colors.items():
        require(tree <= free, "edge collision or out-of-range label", k)
        free -= tree
    return free


def verify(colors, y, expected):
    free = leftover(colors)
    shape(free, 19)
    graph = adjacency(free)
    path = [v for v in graph if v not in (0, y) and len(graph[v]) == 2]
    require(len(path) == 2 and edge(*path) in free, y, path)
    require(sum(v in graph[0] for v in path) == sum(v in graph[y] for v in path) == 1)
    require(len(graph[y]) == expected + 1 and len(graph[0]) == 16 - expected, expected)
    for k, tree in colors.items():
        require(shape(tree, k) == OLD_SHAPE[k], k, tree)


def choices(kind):
    # Label 0 is x. Each head below uses colors on the first 9 labels.
    # Stars on the remaining labels can each move one further leaf.
    y = {"split": 8, "shared": 9, "tie": 6, "path": 5, "first": 8,
         "second": 1, "pendant": 4, "dual": 8, "one": 8}[kind]
    before = ORIGINAL.copy()
    P = {k: degree(y, k) for k in before}
    if kind in ("shared", "tie"):
        r = 1 if kind == "shared" else 2
        K = color(y, r)
        before[K] = relabel(before[K], {y: 0, r: y})
        before[2] = {edge(r, y)}
        if kind == "tie":
            before = swap(before, before.keys() - {2, K}, r, y)
    if kind in ("path", "first", "second", "pendant", "dual"):
        u, z = {"path": (3, 6), "first": (1, 2), "second": (7, 2),
                "pendant": (5, 3), "dual": (6, 5)}[kind]
        A, B, C = color(u, z), color(z, y), color(u, y)
        if kind == "pendant":
            before[A] = relabel(before[A], {u: z, z: 0})
        else:
            before[A] = relabel(before[A], {u: 0})
            before[B] = relabel(before[B], {z: 0})
    if kind == "one":
        u = 6
        A = color(u, y)
        before[A] = relabel(before[A], {u: 0})

    for mask in range(256):
        take = {k for k in range(2, 10) if mask & (1 << (k-2))}
        if kind in ("split", "dual", "one"):
            if 2 in take or (color(1, y) in take) == (color(2, y) in take):
                continue
        elif kind in ("shared", "tie"):
            if (K in take) != (2 in take):
                continue
        elif (A in take) != (C in take):
            continue
        moved = swap(before, take, 0, y)
        total = sum(P[k] for k in take)
        if kind == "one":
            for endpoint in (0, y):
                moved[2] = {edge(endpoint, u)}
                yield moved.copy(), y, total - (A in take) - (endpoint == y)
            continue
        if kind == "split":
            moved[2] = {edge(0, y)}
            total -= 1
        elif kind == "dual":
            moved[2] = {edge(u, z)}
            total -= (A in take) + (B in take)
        elif kind == "shared":
            total += (P[K] - 2) if K not in take else -P[K]
        elif kind == "tie":
            total = sum(degree(r, k) for k in take if k != 2) - (K in take)
        else:
            total -= (B in take) + (C in take)
        yield moved, y, total


def replay():
    for kind in ("split", "shared", "tie", "path", "first", "second",
                 "pendant", "dual", "one"):
        seen, count = set(), 0
        for colors, y, load in choices(kind):
            # Check even degenerate intermediate loads by counting edges.
            free = leftover(colors)
            require(sum(y in e for e in free) == load + 1, kind, load)
            count += 1
            for goal in range(1, 8):
                if goal in seen:
                    continue
                for want in (goal, 15 - goal):
                    if 0 <= want-load <= 9:
                        final = swap(colors, range(10, 10 + want-load), 0, y)
                        verify(final, y, want)
                        seen.add(goal)
                        break
        require(seen == set(range(1, 8)), kind, seen)
        print(f"{kind}: {count} selections, all seven end splits")
    broken = ORIGINAL.copy()
    broken[2] = {edge(1, 3)}
    try:
        leftover(broken)
    except AssertionError:
        pass
    else:
        raise AssertionError("accepted duplicated edge")
    print("PASS: one fixed K18 fixture, 63 exact decompositions, collision rejected")


if __name__ == "__main__":
    replay()
