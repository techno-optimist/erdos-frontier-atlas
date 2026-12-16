"""Linear-time test of every possible common leaf in one tree.

aggregate() combines forests. The first table is keyed by the number
of marked roots capped at two and whether any root transmits a path as
in property 2 of marks.md. The separate set contains feasible root
counts under property 1, ignoring counts above one. add_root() adds a
parent to a forest, obtaining the corresponding one-tree table.
"""


EMPTY = ({(0,False):0},{0})


def aggregate(left,right):
    best = {}
    for (i,a), old in left[0].items():
        for (j,b), new in right[0].items():
            key = min(2,i+j), a or b
            best[key] = max(best.get(key,-1),old+new)
    exact = {i+j for i in left[1] for j in right[1] if i+j<=1}
    return best,exact


def add_root(children):
    best = {}
    for (h,open_), score in children[0].items():
        for marked in (0,1):
            if marked and h:
                continue
            route = h>=2 or (open_ and (marked or h>=1))
            key = marked, bool(route)
            best[key] = max(best.get(key,-1),score+marked)
    return best, {1-h for h in children[1]}


def leaf_tests(edges):
    """Given a zero-based edge list return a dictionary from leaf to success."""
    edges = list(edges)
    n = len(edges)+1
    if n < 2 or n%2:
        raise ValueError("even order required")
    adj = [[] for _ in range(n)]
    for x,y in edges:
        if not 0<=x<n or not 0<=y<n or x==y:
            raise ValueError("invalid edge")
        adj[x].append(y)
        adj[y].append(x)
    parent = [None]*n
    parent[0] = -1
    order = [0]
    children = [[] for _ in range(n)]
    for x in order:
        for y in adj[x]:
            if parent[y] is None:
                parent[y] = x
                children[x].append(y)
                order.append(y)
    if len(order) != n:
        raise ValueError("disconnected")

    # up[y] is sent from y to its parent, down[y] in the opposite direction.
    up, down = [None]*n, [None]*n
    down[0] = EMPTY
    for x in reversed(order):
        part = EMPTY
        for y in children[x]:
            part = aggregate(part,up[y])
        up[x] = add_root(part)
    for x in order:
        prefix = [down[x]]
        for y in children[x]:
            prefix.append(aggregate(prefix[-1],up[y]))
        suffix = EMPTY
        for y in reversed(children[x]):
            prefix.pop()
            down[y] = add_root(aggregate(prefix[-1],suffix))
            suffix = aggregate(up[y],suffix)

    result = {}
    for z in range(n):
        if len(adj[z]) != 1:
            continue
        w, = adj[z]
        if len(adj[w]) != 2:  # Edge or adjacent branch
            result[z] = True
            continue
        x, = (u for u in adj[w] if u!=z)
        best, exact = up[x] if parent[x]==w else down[w]
        result[z] = 0 in exact or 2*best.get((0,True),-1)>=n-2
    return result


def common_leaf(edges, anchor=None):
    result = leaf_tests(edges)
    if anchor is None:
        return any(result.values())
    if anchor not in result:
        raise ValueError("anchor must be a leaf")
    return result[anchor]


if __name__ == "__main__":
    from pathlib import Path
    import runpy
    tests = runpy.run_path(str(Path(__file__).with_name("census.py")))
    for n in range(2,17,2):
        checked = failures = 0
        for edges in tests["catalogue"](n):
            deg = [0]*n
            for x,y in edges:
                deg[x] += 1
                deg[y] += 1
            result = leaf_tests(edges)
            if set(result) != {z for z in range(n) if deg[z]==1}:
                raise ValueError("missing leaves")
            for z,good in result.items():
                if good != (tests["find"](edges,z) is not None):
                    raise ValueError(("disagreement",n,z,edges,good))
                checked += 1
                failures += not good
        print(n, "anchors",checked, "failed",failures,flush=True)
    example = tests["branch_tree"]([(0,1),(0,2),(0,3),(3,4),(4,5)],
                                   [(i,3) for i in (1,1,1,2,2,2,3,3,5,5)])
    if tests["obstruction"](example) or common_leaf(example):
        raise ValueError("unexpected result for 36-vertex example")
    if tests["find"](example) is not None:
        raise ValueError("block search succeeded on 36-vertex example")
    tests["ordinary"](example)
    print(36, "ordinary yes, common leaf no")

    import sys
    if "--through36" in sys.argv:
        compressed = runpy.run_path(str(Path(__file__).with_name("twig.py")))
        for n,want in ((34,(14906,1552,41,0)), (36,(40036,3294,68,1))):
            total = first = second = extra = 0
            for key in compressed["cases"](n):
                edges = compressed["materialize"](key)
                total += 1
                failed = not common_leaf(edges)
                a = tests["obstruction"](edges)
                b = compressed["triangle"](key)
                if a+b > int(failed):
                    raise ValueError(("unexpected success",n,key))
                first += a
                second += b
                extra += int(failed)-a-b
            if (total,first,second,extra) != want:
                raise ValueError(("bad counts",n,total,first,second,extra))
            print(n, "candidates",total, "bipartition",first,
                  "triangle",second, "other",extra,flush=True)
