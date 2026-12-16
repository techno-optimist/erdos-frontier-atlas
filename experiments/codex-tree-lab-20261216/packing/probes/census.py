"""Enumerate trees by their centroids and test the common-leaf rule.

Every tree has a centroid: move toward a component containing more than
half the vertices until no such component exists. The moves cannot reverse.
Two centroids must be adjacent and their edge must split the tree in half.
Indeed, the components from each toward the other cover the whole tree,
both have size at most half, and would overlap for nonadjacent centroids.

Thus at even order 2m a tree is either a pair of rooted m-vertex halves,
joined by the edge between their roots, or a unique centroid with a
multiset of rooted branches of sizes strictly less than m. Rooted types
are themselves multisets of smaller rooted types. Imposing nondecreasing
catalogue indices gives one representative of each unlabelled type.
"""
from itertools import combinations_with_replacement
from pathlib import Path
import runpy

solver = runpy.run_path(str(Path(__file__).with_name("pruning.py")))
find = solver["find"]
ordinary = solver["ordinary"]
branch_tree = solver["branch_tree"]


def forests(size, types, first=0):
    if size == 0:
        yield ()
        return
    for i in range(first, len(types)):
        weight, child = types[i]
        if weight > size:
            break
        for rest in forests(size-weight, types, i):
            yield (child,) + rest


def catalogue(n):
    m = n//2
    smaller = []
    for k in range(1, m):
        new = list(forests(k-1, smaller))
        smaller.extend((k, t) for t in new)
    halves = list(forests(m-1, smaller))

    def build(tree, edges):
        root = len(edges)
        for child in tree:
            edges.append((root,len(edges)+1))
            build(child,edges)

    for a,b in combinations_with_replacement(halves,2):
        edges = []
        build(a+(b,),edges)
        yield edges
    for tree in forests(n-1,smaller):
        edges = []
        build(tree,edges)
        yield edges


def obstruction(edges):
    n = len(edges)+1
    adj = [[] for _ in range(n)]
    for u,v in edges:
        adj[u].append(v)
        adj[v].append(u)
    color = [None]*n
    color[0] = 0
    order = [0]
    for u in order:
        for v in adj[u]:
            if color[v] is None:
                color[v] = 1-color[u]
                order.append(v)
    if len(order) != n:
        raise ValueError("bad catalogue entry")
    leaves = [x for x in order if len(adj[x]) == 1]
    hubs = [x for x in order if len(adj[x]) >= 3]
    a = color[leaves[0]]
    return bool(hubs) and all(color[x] == a and len(adj[adj[x][0]]) == 2
                              for x in leaves) and all(color[x] != a for x in hubs)


def main():
    expected = {
        6: (6,0), 8: (23,0), 10: (106,1), 12: (551,1),
        14: (3159,2), 16: (19320,4), 18: (123867,6)
    }
    for n, want in expected.items():
        total, blocked = 0, 0
        for edges in catalogue(n):
            total += 1
            if len(edges) != n-1:
                raise ValueError("wrong order")
            failed = find(edges) is None
            if failed != obstruction(edges):
                raise ValueError(("unexpected result", edges))
            if failed:
                blocked += 1
                ordinary(edges)
        if (total,blocked) != want:
            raise ValueError((n,total,blocked))
        print(n, "trees", total, "ordinary", total, "no common leaf", blocked)

    example = branch_tree([(0,1),(0,2),(0,3)],
                          [(x,3) for x in (1,1,2,2,3,3)])
    if obstruction(example) or find(example) is not None:
        raise ValueError("expected a separate obstruction")
    ordinary(example)
    print(22, "example outside bipartition test: ordinary yes, common leaf no")


if __name__ == "__main__":
    main()
