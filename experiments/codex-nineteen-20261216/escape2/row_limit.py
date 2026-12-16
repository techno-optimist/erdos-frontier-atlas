"""Witnesses for the four-host lower bound. Run python3 -IB row_limit.py."""
from itertools import combinations, product


def require(ok, message):
    if not ok:
        raise ValueError(message)


def pair(i, j):
    require(i != j, "loop")
    return min(i, j), max(i, j)


def star(i, leaves):
    return {pair(i, j) for j in leaves}


def half(n):
    # High labels 1,...,p and low labels -i with neighbors 1,...,i.
    h = (n - 1) // 2
    p = n - h
    g = set(combinations(range(1, p + 1), 2))
    for i in range(1, h + 1):
        g |= star(-i, range(1, i + 1))
    return g


def check(n, trees):
    need = half(n)
    require(len(trees) == n // 2, "number of requests")
    for size, edges in zip(range(n, 1, -2), trees):
        require(len(edges) == size - 1, "edge count")
        require(edges <= need, "edge outside host or repeated")
        need -= edges
        vertices = {x for e in edges for x in e}
        require(len(vertices) == size, "support size")
        reached = {min(vertices)}
        while True:
            more = {x for e in edges if any(v in reached for v in e) for x in e}
            if more <= reached:
                break
            reached |= more
        require(reached == vertices, "disconnected")
    require(not need, "unused edges")


def finish(n, first, columns):
    """Complete the placement from arbitrary neighborhoods of sizes 1,...,d."""
    rest = half(n)
    for edges in first:
        rest -= edges
    trees = first.copy()
    h = (n - 1) // 2
    extra = set(range(h + 1, n - h + 1))
    while columns:
        d = len(columns)
        x = max(columns)
        clique = columns | extra
        spokes = rest - set(combinations(sorted(clique), 2))
        rows = {}
        for i, j in spokes:
            if i in columns:
                i, j = j, i
            require(i not in clique and j in columns, "bad low neighborhood")
            rows.setdefault(i, set()).add(j)
        require(sorted(map(len, rows.values())) == list(range(1, d + 1)),
                "wrong low degrees")
        components = {v: v for v in columns}
        tree = star(x, extra)
        for i in sorted(rows, key=lambda i: len(rows[i])):
            a = max(rows[i])  # Take x whenever available.
            tree.add(pair(i, a))
            if len(rows[i]) > 1:
                b = min(v for v in rows[i] if components[v] != components[a])
                tree.add(pair(i, b))
                old = components[b]
                for v in columns:
                    if components[v] == old:
                        components[v] = components[a]
        require(len(set(components.values())) == 1, "disconnected columns")
        trees.append(tree)
        rest -= tree
        columns.remove(x)
    if rest:
        trees.append(rest)
    check(n, trees)
    return trees


def prescribe(n, parent):
    """Use every diagonal and any one earlier column per row i >= 2."""
    h = (n - 1) // 2
    a = star(h, range(h + 1, n - h + 1))
    a.add((-1, 1))
    for i in range(2, h + 1):
        a |= star(-i, [i, parent[i - 2]])
    return finish(n, [a], set(range(1, h)))


def saturate(n, k):
    h = (n - 1) // 2
    a = star(h, range(h + 1, n - h + 1))
    for i in range(1, k):
        a.add((-i, i))
    a |= star(-k, range(1, k + 1))
    for i in range(k + 1, h + 1):
        a |= star(-i, [k, i])
    return finish(n, [a], set(range(1, h)))


def double(n, l, k, c):
    """Two-row witness, c = k-1 or k."""
    h = (n - 1) // 2
    require(2 <= l < k <= h and c in (k - 1, k), "bad parameters")
    a = {(-k, c)}
    b = star(-k, set(range(1, k + 1)) - {c})
    for i in range(1, k):
        if i < l:
            a.add((-i, i))
        elif i == l:
            a |= star(-l, range(1, l + 1))
        else:
            a |= star(-i, [i - 1, i])
        if i not in (1, l):
            b.add((-i, 1))
    for i in range(k + 1, h + 1):
        a |= star(-i, [1, i])
        if i == k + 1:
            b |= star(-i, [c, 2 if c != 2 else 3])
        else:
            b |= star(-i, [2, i - 1])
    extra = set(range(h + 1, n - h + 1))
    if k < h:
        a |= star(h, extra | {k})
        b |= star(1, extra | {h})
    else:
        a |= star(1, extra | {h})
        b |= star(h, extra | {h - 1})
    return finish(n, [a, b], set(range(2, h)))


def rows(edges):
    result = [0] * 9
    for u, v in edges:
        if u < 0:
            require(v > 0, "internal row edge")
            result[-u] |= 1 << (v - 1)
    return result


def options():
    # All ways to keep the three column totals on the first four positions.
    cols = [list(combinations(range(4), d)) for d in [3, 2, 1]]
    return {tuple(sorted(sum(1 << j for j, c in enumerate(cs) if i in c)
                         for i in range(4))) for cs in product(*cols)}


def fits(trees, signature):
    # Assign each nonzero row mask to a distinct slot of this tree.
    # Its empty rows fill all the other slots.
    remaining = list(signature) + [15, 31, 63, 127, 255]
    jobs = [(i, mask) for i, edges in enumerate(trees)
            for mask in sorted(rows(edges), reverse=True) if mask]
    used = [0] * len(trees)

    def place(at):
        if at == len(jobs):
            return not any(remaining)
        i, m = jobs[at]
        for j, free in enumerate(remaining):
            if used[i] >> j & 1 or (free & m) != m:
                continue
            used[i] |= 1 << j
            remaining[j] ^= m
            if place(at + 1):
                return True
            remaining[j] ^= m
            used[i] ^= 1 << j
        return False

    return place(0)


def main():
    # Every parent choice up to h=8. Exercise all other witness parameters
    # at small orders, including both parities and the case k=h.
    count = 0
    for n in range(7, 19):
        h = (n - 1) // 2
        for parent in product(*(range(1, i) for i in range(2, h + 1))):
            prescribe(n, parent)
            count += 1
    print("PASS", count, "parent choices for orders 7 through 18")
    count = 0
    for n in range(7, 25):
        for k in range(2, (n - 1) // 2 + 1):
            saturate(n, k)
            count += 1
            for l in range(2, k):
                for c in (k - 1, k):
                    double(n, l, k, c)
                    count += 1
    print("PASS", count, "other witnesses for orders 7 through 24")
    ordinary = (0, 1, 3, 7)
    targets = [(1, 1, 2, 7), (1, 1, 3, 6), (1, 2, 3, 5), (1, 3, 3, 4)]
    menus = options()
    require(menus == set(targets + [ordinary, (0, 3, 3, 5)]), "signature list")
    examples = [saturate(18, 3), prescribe(18, range(1, 8)),
                double(18, 2, 3, 2), double(18, 2, 3, 3)]
    for i, (target, trees) in enumerate(zip(targets, examples), 1):
        found = {m for m in menus if fits(trees, m)}
        require(found == {ordinary, target}, f"witness {i} gave {found}")
        print("PASS witness", i, "only alternative at width three", target)
    damaged = examples[-1]
    damaged[0].remove((3, 8))
    damaged[0].add((1, 3))
    try:
        check(18, damaged)
    except ValueError:
        print("PASS damaged placement rejected")
    else:
        raise ValueError("accepted damaged placement")


if __name__ == "__main__":
    main()
