"""Recognize and draw trees removable from a half-complete graph in one step."""


def half(n):
    """Edges on labels 0,...,n-1 in decreasing order of degree."""
    return {(i, j) for i in range(n) for j in range(i + 1, n - i)}


def neighbours(n, edges):
    out = [[] for _ in range(n)]
    for u, v in edges:
        if u not in range(n) or v not in range(n) or u == v:
            raise ValueError("edge outside the graph or loop")
        out[u].append(v)
        out[v].append(u)
    return out


def vertices(n, edges):
    if n < 2 or len(edges) != n-1:
        raise ValueError("expected a tree of order at least two")
    adj = neighbours(n, edges)
    visited, todo = {0}, [0]
    while todo:
        for v in adj[todo.pop()]:
            if v not in visited:
                visited.add(v)
                todo.append(v)
    if len(visited) != n:
        raise ValueError("not a tree")
    return adj


def zipper(order, weight):
    """Read a candidate left-to-right order and return its core edges."""
    if not order:
        return
    i, j = 0, len(order)-1
    x, y = weight[order[i]], weight[order[j]]
    while i < j:
        yield order[i], order[j]
        if x <= y:
            i += 1
            x += weight[order[i]]
        else:
            j -= 1
            y += weight[order[j]]


def candidates(core, weight):
    """Yield at most four vertex orders for a weighted core."""
    if len(core) <= 2:
        yield list(core)
        return
    spine = {v: [w for w in a if len(core[w]) >= 2]
             for v, a in core.items() if len(a) >= 2}
    if any(len(a) > 2 for a in spine.values()):
        return
    for first, adj in spine.items():
        if len(adj) > 1:
            continue
        path, prev, u = [], None, first
        while u is not None:
            path.append(u)
            prev, u = u, next((w for w in spine[u] if w != prev), None)
        sides = [[], []]
        for i, v in enumerate(path):
            sides[i % 2].append(v)
            leaves = [w for w in core[v] if w not in spine]
            if i == len(path)-1:
                heavy = max(range(len(leaves)), key=lambda j: weight[leaves[j]])
                leaves[heavy], leaves[-1] = leaves[-1], leaves[heavy]
            sides[1 - i % 2].extend(leaves)
        order = sides[0] + sides[1][::-1]
        yield order
        yield order[::-1]


def recognize(n, edges):
    """Return an order certifying strict removal, or None if impossible."""
    adj = vertices(n, edges)
    w = [len(a)-1 for a in adj]
    core = {v: [x for x in a if w[x]] for v, a in enumerate(adj) if w[v]}
    actual = {frozenset((v, x)) for v, a in core.items() for x in a}
    for order in candidates(core, w):
        if {frozenset(e) for e in zipper(order, w)} == actual:
            return order
    return None


def realize(n, edges):
    """Return the vertex maps for the original tree and H_(n-2), or None."""
    order = recognize(n, edges)
    if order is None:
        return None
    if n == 2:
        return [0, 1], []
    adj = neighbours(n, edges)
    partial = 0
    placed = [-1]*n
    for v in order:
        placed[v] = partial + (2*partial > n-2)
        partial += len(adj[v])-1
    spots = [placed[v] for v in order]
    inverse = list(range(n))
    follow = list(range(n))
    for u, v in zip(spots, spots[1:] + [n-1]):
        follow[u] = v
        inverse[v] = u
    # On untouched labels, a leaf has exactly one adjacent core label in
    # the removed tree. The possible leaves at i form [n-f(i), n-i).
    moved = set(spots)
    for v in order:
        i = placed[v]
        labels = iter(j for j in range(n-follow[i], n-i) if j not in moved)
        for leaf in adj[v]:
            if len(adj[leaf]) == 1:
                placed[leaf] = next(labels)
        if next(labels, None) is not None:
            raise ArithmeticError("unused leaf")
    return placed, inverse[1:n-1]


def check(n, edges, witness):
    """Inspect the two distinct edge sets directly."""
    f, g = witness
    if sorted(f) != list(range(n)) or len(g) != n-2:
        raise ValueError("tree or residual map size")
    if len(set(g)) != len(g) or not set(g) <= set(range(n)):
        raise ValueError("residual injection")
    t = {tuple(sorted((f[i], f[j]))) for i, j in edges}
    h = {tuple(sorted((g[i], g[j]))) for i, j in half(n-2)}
    if len(t) != n-1 or t & h or t | h != half(n):
        raise ValueError("edge partition")
    return True
