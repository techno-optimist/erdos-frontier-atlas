#!/usr/bin/env python3
"""Independent two-copy count via decorated multisets and unrooted centroids."""
from collections import Counter
from functools import lru_cache


def require(ok, *context):
    if not ok:
        raise AssertionError(context)


@lru_cache(None)
def catalog(n, incoming):
    return tuple(grow(n, incoming))


def grow(n, incoming=0):
    # Edge types 0,1,2 put blue on neither, left or right. All nonzero
    # edges at one vertex have to agree. One vertex can be distinguished
    # as the free root, provided all its incident edges have type zero.
    pool = [(k, c, mark, tree) for k in range(1, n) for c in range(3)
            for mark, tree in catalog(k, c)]

    def walk(remaining, first, root, marked, used, children):
        if not remaining:
            yield marked, (root, children)
            return
        for j in range(first, len(pool)):
            k, c, mark, tree = pool[j]
            if k > remaining:
                break
            if (mark and marked) or (c and (root or (used and used != c))):
                continue
            # Nondecreasing indices generate multisets, including repeats.
            yield from walk(remaining-k, j, root, marked or mark, used or c,
                            children+((c, tree),))

    for root in range(1 if incoming else 2):
        yield from walk(n-1, 0, root, root, incoming, ())


def canonical(G, n):
    # Find the vertices whose removal leaves no component larger than n/2.
    base = next(i for i, row in enumerate(G) if row)
    order, parent = [base], {base: -1}
    for i in order:
        for j in G[i]:
            if j != parent[i]:
                require(j not in parent)
                order.append(j)
                parent[j] = i
    require(len(order) == n and sum(map(len, G)) == 2*n-2)
    sizes = [1]*19
    centroids = []
    for i in reversed(order):
        valid = True
        for j in G[i]:
            if j != parent[i]:
                sizes[i] += sizes[j]
                valid = valid and 2*sizes[j] <= n
        if valid and 2*sizes[i] >= n:
            centroids.append(i)

    def shape(i, p):
        return "1" + "".join(sorted(shape(j, i) for j in G[i] if j != p)) + "0"

    return int(max(shape(c, -1) for c in centroids), 2)


def instance(code):
    base = [[] for _ in range(18)]
    r = -1
    count = 0

    def edge(G, i, j):
        G[i].append(j)
        G[j].append(i)

    def visit(tree):
        nonlocal r, count
        mark, children = tree
        i = count
        count += 1
        if mark:
            r = i
        for c, child in children:
            j = visit(child)
            for side in range(2):
                color = (c == side+1)
                base[i+9*side].append((j+9*side, color))
                base[j+9*side].append((i+9*side, color))
        return i

    visit(code)
    require(r >= 0 and count == 9)
    base[0].append((9, False))
    base[9].append((0, False))
    R, T = ([[] for _ in range(19)] for _ in range(2))
    edge(R, 18, r)
    old = [r]
    tally = 0
    for v in old:
        for w, blue in base[v]:
            if w in old:
                continue
            old.append(w)
            edge(T if blue else R, v, w)
            tally += blue
            if w != r+9:  # reserve the spoke at the reflected free root
                edge(R if blue else T, 18, w)
    if not tally:
        return None
    key = (canonical(R, 19) << 34) | canonical(T, 17)
    single = any(len(R[i])+len(T[j]) == 18 and any(len(R[a]) == 1 for a in R[i])
                 for i in range(19) for j in range(19))
    core = any(sum(len(R[j]) > 1 for j in row) > 2 for row in R)
    return key, tally + 8*single + 16*core


def check():
    pairs = {}
    cuts = 0
    for marker, code in grow(9):
        if marker:
            result = instance(code)
            if result:
                cuts += 1
                key, flags = result
                require(pairs.setdefault(key, flags) == flags)
    require(cuts == 439437, cuts)
    catalog.cache_clear()
    expected = [
        (0, 0, 334716, 167824, [16324, 55968, 102751, 95254, 50360, 13000, 1059]),
        (8, 0, 276246, 147565, [2558, 24920, 90855, 93694, 50181, 12981, 1057]),
        (8, 16, 237969, 128191, [2328, 22365, 80604, 81248, 41446, 9299, 679]),
    ]
    for reject, accept, count, rows, hist in expected:
        z = [k for k, f in pairs.items() if not f & reject and f & accept == accept]
        freq = Counter(pairs[k] & 7 for k in z)
        result = len(z), len({k >> 34 for k in z}), len({k & ((1 << 34)-1) for k in z})
        print(result, [freq[i] for i in range(1, 8)])
        require(result == (count, rows, 285))
        require([freq[i] for i in range(1, 8)] == hist)
    print("PASS: independent decorated-tree census")


if __name__ == "__main__":
    check()
