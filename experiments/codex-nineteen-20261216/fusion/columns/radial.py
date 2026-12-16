"""Independent small placement test and construction. Python 3.9+, no inputs."""
from collections import Counter
from itertools import combinations


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def host(n):
    return {(i, j) for i, j in combinations(range(n), 2) if i+j < n}


def image(edges, labels):
    return {tuple(sorted((labels[i], labels[j]))) for i, j in edges}


def partitions(total, low=1):
    if not total:
        yield ()
    for first in range(low, total+1):
        for tail in partitions(total-first, first):
            yield (first, *tail)


def candidates(n):
    for d in range(3, n-2):
        for b in partitions(n-3-d):
            if 3 <= len(b) <= d:
                yield d, b


def predicted(n):
    return {(d, b) for d, b in candidates(n) if sum(b[:-1]) <= d+1}


def inspect(graph, n, d, b):
    """Check a particular residual tree by tracing its arms from the center."""
    adj = [set() for _ in range(n)]
    for i, j in graph:
        adj[i].add(j)
        adj[j].add(i)
    need(len(graph) == n-3 and adj.count(set()) == 2, "tree size")
    for u in range(n):
        if len(adj[u]) != d:
            continue
        seen = {u} | adj[u]
        loads = []
        for v in adj[u]:
            leaves = adj[v] - {u}
            if leaves & seen or any(len(adj[w]) != 1 for w in leaves):
                break
            if leaves:
                loads.append(len(leaves))
            seen.update(leaves)
        else:
            if tuple(sorted(loads)) == b and len(seen) == n-2:
                return
    raise ValueError("shape")


def construction(n, d, b):
    # Consecutive partial sums give the strict placement after adding
    # two leaves to the center. Map old labels 1..n-2 by inverse images.
    chain, total = [0], 0
    for part in (*b, d+1):
        total += part
        chain.append(total + int(2*total > n-2))
    inverse = dict(zip(chain[1:], chain))
    old = [inverse.get(v, v) for v in range(1, n-1)]
    need(len(set(old)) == n-2, "old labels")
    graph = host(n)
    copy = image(host(n-2), old)
    need(copy <= graph, "host embedding")
    tree = graph-copy
    degrees = Counter(u for edge in tree for u in edge)
    u = chain[-2]
    extra = [edge for edge in sorted(tree) if u in edge and
             any(degrees[v] == 1 for v in edge)][:2]
    inspect(tree-set(extra), n, d, b)


def placements(n):
    """Independent of degree intervals. Choose a universal vertex, then
    its pendant neighbor. Recurse on the remaining host with two fewer
    vertices. At order 2 identify the two orientations of the same edge.
    """
    def put(pool, left):
        if not left:
            yield ()
        elif left == 1:
            for u in pool:
                yield (u,)
        elif left == 2:
            for u, v in combinations(pool, 2):
                if u+v < n:
                    yield (u, v)
        else:
            for u in pool:
                near = tuple(v for v in pool if v != u and u+v < n)
                if len(near) < left-1:
                    continue
                for v in near:
                    for sub in put(tuple(w for w in near if w != v), left-2):
                        yield (u, *sub, v)

    yield from put(tuple(range(n)), n-2)


def exhaustive(n):
    big, small = host(n), host(n-2)
    found, count = set(), 0
    for labels in placements(n):
        count += 1
        g = big-image(small, labels)
        need(len(g) == n-1, "bad recursive placement")
        adj = [set() for _ in range(n)]
        for u, v in g:
            adj[u].add(v)
            adj[v].add(u)
        # Deleting edges can only shrink the set of nonleaves.
        core = {v for v in range(n) if len(adj[v]) >= 2}
        centers = [v for v in core if len(core & adj[v]) >= 3]
        if not centers:
            continue
        for (i, j), (k, l) in combinations(g, 2):
            adj[i].remove(j)
            adj[j].remove(i)
            adj[k].remove(l)
            adj[l].remove(k)
            if adj.count(set()) == 2:
                remaining = {v for v in core if len(adj[v]) >= 2}
                if len(remaining) >= 4:
                    for u in centers:
                        hubs = remaining-{u}
                        if u in remaining and hubs <= adj[u] and all(
                                not (adj[v] & hubs) for v in hubs):
                            # The core is a star. Exclude detached leaf pairs.
                            b = tuple(sorted(len(adj[v])-1 for v in hubs))
                            d = len(adj[u])
                            if d+sum(b) == n-3:
                                found.add((d, b))
            adj[i].add(j)
            adj[j].add(i)
            adj[k].add(l)
            adj[l].add(k)
    need(found == predicted(n), "placement mismatch at " + str(n))
    print("n", n, "placements", count, "attainable shapes", len(found))


def main():
    old = (0, 2, 3, 4, 6, 5, 1, 8, 9, 10, 11)
    edges = image(host(11), old)
    need(edges <= host(13) and len(set(old)) == 11, "two-hub example")
    inspect(host(13) - edges - {(0, 12), (1, 7)}, 13, 2, (4, 4))
    for n in range(9, 14):
        exhaustive(n)
    all_shapes, accepted = set(candidates(19)), predicted(19)
    need((len(all_shapes), len(accepted)) == (166, 126), "count at 19")
    need((4, (3, 3, 3, 3)) in all_shapes-accepted, "four equal loads")
    for d, b in accepted:
        construction(19, d, b)
    print("n 19, explicit placements", len(accepted), "excluded by theorem",
          len(all_shapes-accepted))


if __name__ == "__main__":
    main()
