"""Independent order-seven audit by edge subsets and Prüfer words."""
from itertools import combinations, product
import sys


def require(test):
    if not test:
        raise ArithmeticError("independent census check failed")


def shape(edges):
    """An unrooted tree encoded by its center or unordered pair of centers."""
    adj = {}
    for u, v in edges:
        adj.setdefault(u, []).append(v)
        adj.setdefault(v, []).append(u)
    if len(adj) != len(edges) + 1:
        return None
    start = next(iter(adj))
    stack = [start]
    seen = {start}
    while stack:
        for y in adj[stack.pop()]:
            if y not in seen:
                stack.append(y)
                seen.add(y)
    if len(seen) < len(adj):
        return None
    full = {x: list(row) for x, row in adj.items()}
    layer = [v for v in adj if len(adj[v]) == 1]
    while len(adj) > 2:
        if not layer:
            return None
        parents = set()
        for u in layer:
            if len(adj[u]) != 1:
                return None
            v = adj[u][0]
            adj[v].remove(u)
            parents.add(v)
            del adj[u]
        layer = [v for v in parents if len(adj[v]) == 1]

    def branch(v, parent):
        return "(" + "".join(sorted(branch(w, v) for w in full[v] if w != parent)) + ")"
    if len(adj) == 1:
        return branch(next(iter(adj)), None)
    u, v = sorted(adj)
    return "/".join(sorted((branch(u, v), branch(v, u))))


def prufer(word):
    unused = set(range(len(word)+2))
    for j, v in enumerate(word):
        u = min(unused.difference(word[j:]))
        yield u, v
        unused.remove(u)
    yield tuple(unused)


def host_id(edges):
    ns = {i: set() for i in range(11)}
    for x, y in edges:
        ns[x].add(y)
        ns[y].add(x)
    centers = []
    for d in (6, 4, 2):
        choices = [u for u in ns if len(ns[u]) == d]
        require(len(choices) == 1)
        x = choices[0]
        centers.append(x)
        for v in ns.pop(x):
            ns[v].remove(x)
    mapping = {x: i for i, x in enumerate(centers)}
    matrix = [0]*11
    for x, y in edges:
        if x in mapping:
            matrix[y] |= 1 << mapping[x]
        if y in mapping:
            matrix[x] |= 1 << mapping[y]
    return tuple(matrix[x] for x in centers) + tuple(sorted(matrix[x] for x in ns))


def generate():
    # Fix neighbors of the last center freely by permuting outside labels.
    for b in combinations(range(2, 11), 4):
        for a in combinations(range(1, 11), 6):
            yield ((2, 3), (2, 4)) + tuple((1, x) for x in b) + tuple((0, x) for x in a)


def coverage(edges):
    pairs = set()
    for idx in combinations(range(12), 6):
        t = shape([edges[i] for i in idx])
        if t is None:
            continue
        rest = [e for i, e in enumerate(edges) if i not in idx]
        for i, j in combinations(range(6), 2):
            if set(rest[i]).isdisjoint(rest[j]):
                continue
            u = shape([e for h, e in enumerate(rest) if h != i and h != j])
            if u is not None:
                pairs.add((t, u))
    return pairs


def from_line(line):
    values = list(map(int, line.split()))
    require(len(values) == 12 and values[-1] == 0)
    for i in range(11):
        require(0 <= values[i] < 2048 and not (values[i] >> i & 1))
        for j in range(i):
            require((values[i] >> j & 1) == (values[j] >> i & 1))
    return [(i, j) for i, j in combinations(range(11), 2) if values[i] >> j & 1]


def main():
    forms = {}
    for k in (5, 7):
        forms[k] = {shape(list(prufer(w))) for w in product(range(k), repeat=k-2)}
        require(None not in forms[k] and len(forms[k]) == {5: 3, 7: 11}[k])
    target = set(product(forms[7], forms[5]))
    pool = {host_id(e): e for e in generate()}
    seen = set()
    for host, edges in pool.items():
        matches = coverage(edges)
        require(matches <= target)
        if matches == target:
            seen.add(host)
    print("Peeling candidates", len(pool), "universal", len(seen))
    require(len(seen) == 22)
    if len(sys.argv) == 2:
        with open(sys.argv[1], encoding="utf8") as f:
            listed = [host_id(from_line(row)) for row in f]
        require(len(listed) == len(seen) and set(listed) == seen)
        print("Exact agreement with all 22 rows")


if __name__ == "__main__":
    main()
