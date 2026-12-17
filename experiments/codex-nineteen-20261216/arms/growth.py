"""Replays for growth.md, using Python 3.9+ and the neighboring check.py."""
from collections import Counter
from math import ceil
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import pair, partitions, reject, require, shape, subset


def even_sums():
    count = 0
    for length in range(2, 13):
        for extra in range(2 * length - 2):
            for parts in partitions(extra):
                if len(parts) <= length:
                    seq = [1] * (length - len(parts)) + [x + 1 for x in parts]
                    ways = subset(dict(enumerate(seq)))
                    require(set(range(0, length, 2)) <= ways.keys(), "even sum missing")
                    count += 1
    require(2 not in subset(dict(enumerate([1, 3, 3, 3]))), "gap example")
    print(count, "lists, plus a gap at total 3R-2")
    count = 0
    for length in range(4, 13):
        size = 2*length+1
        for seq in partitions(size):
            if len(seq) < length:
                continue
            missing = set(range(1, length+1)) - subset(dict(enumerate(seq))).keys()
            require(missing in (set(), {1}, {length}), "double-star split")
            count += 1
    print(count, "double-star lists")


def start(n, mode):
    labels = set(range(n))
    if mode == "nested":
        return 2, {n-i: [(i, j) for j in range(i+1, n)] for i in range(n-1)}

    # Strip the universal vertex and the last label of each parity host.
    x, y = mode, n - 1
    require(n % 2 and x in (0, 1), "invalid restoration")
    trees = {}
    for row in (sorted(labels - {x, y}), list(range(y, 0, -1))):
        while len(row) >= 2:
            trees[len(row)] = [(row[0], j) for j in row[1:]]
            row = row[1:-1]
    w = n // 2
    trees[n] = trees[n-2] + [(x, w), (0, y)]
    trees[n-2] = [(x, j) for j in sorted(labels - {x, w, y})]
    return x, trees


def readback(trees):
    n = max(trees)
    owners, graphs = {}, {}
    for k in range(2, n+1):
        g = graphs[k] = {}
        require(len(trees[k]) == k-1, "edge count")
        for i, j in trees[k]:
            edge = pair(i, j)
            require(0 <= min(edge) < max(edge) < n, "bad edge")
            require(edge not in owners, "duplicate")
            owners[edge] = k
            g.setdefault(i, set()).add(j)
            g.setdefault(j, set()).add(i)
        seen, todo = set(), [next(iter(g))]
        while todo:
            i = todo.pop()
            if i not in seen:
                seen.add(i)
                todo.extend(g[i] - seen)
        require(len(seen) == len(g) == k, "not a tree")
    require(len(owners) == n*(n-1)//2, "missing edges")
    return owners, graphs


def inspect(trees, x, hubs, shapes):
    owners, graphs = readback(trees)
    for k, canonical in shapes.items():
        require(shape(graphs[k]) == canonical, "donor changed")
    g = graphs[max(trees)-2]
    require(hubs.keys() <= g[x], "detached hub")
    degrees = {v: len(adj)-1 for v, adj in g.items() if v != x and len(adj) >= 2}
    require(degrees == hubs, "branch sizes")
    return owners, graphs


def groups(owners, donors, x, v, U, hubs, loan=()):
    n = max(donors)
    ids = {k: k for k in donors}

    def join(i, j):
        old, new = ids[i], ids[j]
        for k in ids:
            if ids[k] == old:
                ids[k] = new

    for z in set(range(n)) - U - hubs.keys() - {x}:
        join(owners[pair(x, z)], owners[pair(v, z)])
    counted = U - {v}
    forbidden = set(hubs)
    for u, s, k in loan:
        join(owners[pair(v, s)], k)
        counted.remove(s)
        forbidden.add(u)
    off = {ids[owners[pair(v, t)]] for t in forbidden}
    weights = Counter(ids[owners[pair(v, s)]] for s in counted)
    return ids, {key: w for key, w in weights.items() if key not in off}


def convert(trees, x, v, U, ids, weights, size, loan=()):
    keys = subset(weights)[size]
    chosen = {k for k in ids if ids[k] in keys}
    suppliers = {k: u for u, s, k in loan}
    target = max(trees)-2

    def label(i, k):
        if suppliers.get(k) == i:
            return v if k in chosen else x
        if k in chosen:
            return v if i == x else x if i == v else i
        return i

    result = {k: [(label(i, k), label(j, k)) for i, j in trees[k]] for k in ids}
    edges = {pair(i, j) for i, j in trees[target]}
    for k in chosen:
        for i, j in trees[k]:
            if v in (i, j):
                s = j if i == v else i
                if s in U:
                    edges.remove(pair(x, s))
                    edges.add(pair(v, s))
    for u, s, k in loan:
        edges.remove(pair(v if k in chosen else x, s))
        edges.add(pair(u, s))
    result[target] = sorted(edges)
    return result


def find_loan(ordinary, available, b):
    for u in sorted(available):
        leaves = []
        for k, graph in ordinary.items():
            adj = graph.get(u, set())
            if adj <= available:
                if len(adj) == b:
                    return [(u, s, k) for s in adj]
                if len(adj) == 1:
                    leaves.append((u, next(iter(adj)), k))
        if len(leaves) >= b:
            return leaves[:b]
    return []


def two(n, mode):
    x, trees = start(n, mode)
    owners, graphs = readback(trees)
    A = graphs[n-2][x]
    donors = {k: shape(g) for k, g in graphs.items() if k != n-2}
    restored = mode != "nested"
    ordinary = {k: graphs[k] for k in donors if x not in graphs[k]
                and (not restored or k <= n-3)}
    m = (n-1)/2
    checked = 0
    for b in ([1, 2] if restored else [2]):
        good = []
        for v in sorted(A):
            _, before = groups(owners, donors, x, v, A, {})
            if len(before) < m-2:
                continue
            loan = find_loan(ordinary, A-{v}, b)
            if loan:
                good.append((len(before), v, loan))
        length, v, loan = max(good)
        require(length >= m-1 if restored and b == 2 else length >= m-2, "few groups")
        ids, weights = groups(owners, donors, x, v, A, {}, loan)
        require(sum(weights.values()) <= 3*len(weights)-3, "weight threshold")
        for a in range(2, int(m)-(4 if restored else 5), 2):
            new = convert(trees, x, v, A, ids, weights, a, loan)
            inspect(new, x, {v: a, loan[0][0]: b}, donors)
            checked += 1
    return checked


def repeat(n, mode, sizes, large_last=False):
    x, trees = start(n, mode)
    owners, graphs = readback(trees)
    donors = {k: shape(g) for k, g in graphs.items() if k != n-2}
    m = (n-1)/2
    initial = sizes[:-1] if large_last else sizes
    require(6*sum(initial) <= m+2 and all(d > 0 for d in sizes), "total too large")
    hubs = {}
    for d in sizes:
        U = graphs[n-2][x] - hubs.keys()
        if d % 2:
            require(not hubs and mode != "nested", "odd step")
            v = max(sorted(U), key=lambda i: len(groups(owners, donors, x, i, U, hubs)[1]))
        else:
            v = max(sorted(U), key=lambda i: sum(i in graphs[k] for k in donors))
        ids, weights = groups(owners, donors, x, v, U, hubs)
        if large_last and len(hubs) == len(sizes)-1:
            r = len(hubs) + sum(hubs.values())
            J = ceil((2*m-1)*(m-1-r)/(2*m-2-r))-2-r
            require(3*J >= 2*m-r and d < J and d % 2 == 0, "last size")
            require(len(weights) >= J and sum(weights.values()) <= 3*J-3, "last groups")
        elif d % 2:
            require(len(weights) >= m-1, "first step")
        else:
            require(3*len(weights)-sum(weights.values()) >= 2*d, "small weights")
        trees = convert(trees, x, v, U, ids, weights, d)
        hubs[v] = d
        owners, graphs = inspect(trees, x, hubs, donors)
    reject(lambda: inspect(trees, x, {**hubs, v: d+1}, donors), "branch sizes")


def main():
    even_sums()
    trials = sum(two(n, "nested") for n in range(25, 41))
    trials += sum(two(n, x) for n in range(21, 40, 2) for x in (0, 1))
    print(trials, "two-branch conversions")
    counts = Counter()
    for total in range(4, 9):
        n = 12*total-3
        for seq in partitions(total):
            odd = [d for d in seq if d % 2]
            if len(odd) > 1 or len(seq) < 2:
                continue
            sizes = odd + [d for d in seq if d % 2 == 0]
            modes = [0, 1] if odd else [0, 1, "nested"]
            starts = [(n, mode) for mode in modes]
            if not odd:
                starts.append((n+1, "nested"))
            for order, mode in starts:
                repeat(order, mode, sizes)
                counts["runs"] += 1
                counts["steps"] += len(seq)
                counts["rejections"] += 1
    repeat(69, "nested", (2, 2, 22), large_last=True)
    print("PASS", dict(counts), "plus (2,2,22) at 69")


if __name__ == "__main__":
    main()
