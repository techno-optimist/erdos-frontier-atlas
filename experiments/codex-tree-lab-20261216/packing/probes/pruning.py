"""Exact common-leaf search by removing blocks of vertices.

Use find(edges) with a zero-based edge list on an even number of labels.
It returns None or a pair (host labels, star centers), checked edge by edge.
Python 3.9+, no external dependencies.
"""
from functools import lru_cache
from itertools import combinations


def members(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask -= bit


def count(mask):
    return bin(mask).count("1")


def verify(edges, image, centers, common=True):
    n = len(image)
    if sorted(image) != list(range(n)) or len(centers) != n//2-1:
        raise ValueError("bad labels")
    graph = {(i,j) for i,j in combinations(range(n), 2) if i+j<n}
    placed = {tuple(sorted((image[i],image[j]))) for i,j in edges}
    if len(placed) != n-1 or not placed <= graph:
        raise ValueError("bad largest tree")
    if common and sum(n//2 in edge for edge in placed) != 1:
        raise ValueError("common leaf missing")
    graph -= placed
    for j, center in enumerate(centers):
        star = {edge for edge in graph if center in edge}
        if len(star) != n-3-2*j or (common and sum(n//2 in edge for edge in star) != 1):
            raise ValueError("bad smaller star")
        graph -= star
    if graph:
        raise ValueError("leftover edges")


def find(edges, anchor=None):
    edges = list(edges)
    n = len(edges)+1
    if n < 2 or n%2:
        raise ValueError("even order required")
    adj = [0]*n
    for x,y in edges:
        if not 0<=x<n or not 0<=y<n or x==y or adj[x]>>y&1:
            raise ValueError("invalid edge")
        adj[x] |= 1<<y
        adj[y] |= 1<<x
    full = (1<<n)-1
    reached = 1
    todo = 1
    while todo:
        x = next(members(todo))
        todo ^= 1<<x
        todo |= adj[x] & ~reached
        reached |= adj[x]
    if reached != full:
        raise ValueError("disconnected")
    if anchor is not None and (anchor not in range(n) or count(adj[anchor]) != 1):
        raise ValueError("anchor must be a leaf")

    def rooted(z):
        w, = members(adj[z])
        order = [z]
        child = adj.copy()
        desc = [1<<x for x in range(n)]
        path = desc.copy()
        seen = 1<<z
        for x in order:
            if child[x] & seen:
                raise ValueError("cycle")
            for y in members(child[x]):
                order.append(y)
                child[y] ^= 1<<x
                path[y] |= path[x]
                seen |= 1<<y
        if seen != full:
            raise ValueError("disconnected")
        for x in reversed(order):
            for y in members(child[x]):
                desc[x] |= desc[y]

        def cut_leaves(state, allowed, num):
            if not num:
                yield state, []
                return
            # Any eligible final set can be removed in reverse tree order.
            def visit(rest, before, left):
                if not left:
                    yield rest, []
                    return
                for i in range(before-1, -1, -1):
                    x = order[i]
                    if rest & allowed & (1<<x) and not child[x] & rest:
                        for tail, xs in visit(rest^(1<<x), i, left-1):
                            yield tail, [x]+xs
            yield from visit(state, n, num)

        @lru_cache(None)
        def search(state):
            half = count(state)//2
            if half == 1:
                return ((w, (), (z,)),)
            if count(adj[w] & state) >= half+1:
                near = list(members(child[w] & state))
                leaves = [z]+near[:half-1]
                last = near[half-1]
                keep = sum(1<<x for x in leaves+[w,last])
                skip = [x for x in reversed(order) if (state & ~keep)>>x&1]
                return ((w, tuple(skip+[last]), tuple(leaves)),)
            for v in reversed(order[2:]):
                if not state>>v&1:
                    continue
                sub = desc[v] & state
                size = count(sub)
                kids = list(members(child[v] & state))
                for q in range((size+1)//2, min(len(kids),half-1)+1):
                    extra = 2*q-size
                    outside = state & ~(path[v]|sub)
                    if count(outside)<extra:
                        continue
                    for trimmed, donation in cut_leaves(state, outside, extra):
                        tail = search(trimmed ^ sub)
                        if tail is None:
                            continue
                        leaves = kids[:q]
                        keep = sum(1<<x for x in leaves+[v])
                        skip = [x for x in reversed(order) if (sub & ~keep)>>x&1]
                        return ((v, tuple(skip+donation), tuple(leaves)),)+tail
            return None

        blocks = search(full)
        if blocks is None:
            return None
        p, centers = [-1]*n, []
        offset = 0
        for v, skip, leaves in blocks:
            q = len(leaves)
            p[v] = offset
            for i,x in enumerate(skip,1):
                p[x] = offset+i
                centers.append(offset+i)
            if v != w:
                centers.append(offset)
            # Give each leaf a usable low rank. Its last skipped neighbor,
            # if any, can impose a lower bound on that rank.
            slots = set(range(offset+1, offset+q+1))
            if v == w:
                p[z] = n//2
                slots.remove(n//2)
            for x in leaves:
                if x == z:
                    continue
                demand = max((p[y] for y in skip if adj[x]>>y&1), default=-1)
                if demand >= 0:
                    slots.remove(demand+1)
                    p[x] = n-demand-1
            for x in leaves:
                if p[x] == -1:
                    p[x] = n-slots.pop()
            offset += q
        verify(edges,p,centers)
        return p, centers

    for z in range(n):
        if count(adj[z])==1 and (anchor is None or z==anchor):
            result = rooted(z)
            if result is not None:
                return result
    return None


def ordinary(edges):
    """Construct an unrestricted packing for a tree given on 0,...,n-1."""
    edges = list(edges)
    n = len(edges)+1
    if n == 2:
        return find(edges)
    adj = [set() for _ in range(n)]
    for u,v in edges:
        adj[u].add(v)
        adj[v].add(u)
    for leaf in range(n):
        if len(adj[leaf]) != 1:
            continue
        w, = adj[leaf]
        if len(adj[w]) >= 3:
            result = find(edges, leaf)
            if result is None:
                raise ValueError("failed adjacent-branch case")
            return result
    leaf = next(i for i in range(n) if len(adj[i]) == 1)
    w, = adj[leaf]
    keep = [i for i in range(n) if i not in (w,leaf)]
    rename = dict(zip(keep,range(n-2)))
    smaller = [(rename[u],rename[v]) for u,v in edges if u in rename and v in rename]
    small_labels, small_centers = ordinary(smaller)
    image = [-1]*n
    image[w] = 0
    image[leaf] = n-1
    for i, x in enumerate(keep):
        image[x] = 1+small_labels[i]
    centers = [0]+[x+1 for x in small_centers]
    verify(edges,image,centers,common=False)
    return image, centers


def branch_tree(hubs, twigs):
    """hubs is the core edge list. Each pair in twigs gives a hub and length."""
    e = list(hubs)
    n = len(e)+1
    for start, length in twigs:
        for _ in range(length):
            e.append((start,n))
            start = n
            n += 1
    return e


if __name__ == "__main__":
    for arms in [(3,3,3), (5,3,3,3,3), (3,3,2,1)]:
        tree = branch_tree([], [(0,r) for r in arms])
        print(arms, find(tree))
    example = branch_tree([(0,1),(0,2),(0,3)],
                          [(u,3) for u in (1,1,2,2,3,3)])
    print("22 vertices", find(example))
