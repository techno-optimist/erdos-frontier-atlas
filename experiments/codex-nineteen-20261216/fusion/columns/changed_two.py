"""Every positive changed-host construction for two hubs through order 40."""
from collections import Counter, defaultdict
from pathlib import Path
import runpy


older = runpy.run_path(str(Path(__file__).with_name("changed_tie.py")))
host, image, need, inspect, perm = (older[k] for k in ("host", "image", "need", "inspect", "perm"))


def degrees(graph):
    return Counter(v for edge in graph for v in edge)


def build(n, d, b, c):
    if b <= d:
        need(older["build"](n, d, (b, c)) == "center", "center construction")
        return "center"
    W = n-2
    if d == 2 or b == c:
        kind = "first"
        bands = [(0,b+1), (b+d-1,W-1), (c+1,c+d), (W-1,W), (c+d,c+d-1)]
        spare = (0,n-1)
        move = {0: 1, 1: 2, 2: 0}
    elif c == b+1:
        kind = "second"
        bands = [(0,b+2), (b+d,W-1), (b+1,b+d), (W-1,W),
                 (0,1), (1,0), (b+2,b+1)]
        spare = (0,n-2)
        move = {1: 2, 2: 1}
    else:
        return None

    graph = host(n)
    K = degrees(graph)
    slots = defaultdict(list)
    for i in range(n):
        K[i] -= 1
        slots[K[i]].append(i)
    L = dict(K)
    labels = []
    for lo, hi in bands:
        need(slots[hi], "bad right endpoint")
        v = slots[hi].pop()
        L[v] = lo
        labels.append(v)

    order = sorted(range(n), key=lambda i: -L[i])
    copy = image(host(n-2), order[:n-2])
    got = degrees(copy)
    need(copy <= graph and all(got[i] == L[i] for i in range(n)), "smaller copy")
    unused = {spare, tuple(sorted(labels[:2]))}
    need(unused <= graph-copy, "spare edges")
    tree = graph-copy-unused

    copy, tree = perm(copy, move), perm(tree, move)
    changed = (graph-{(0,n-2)}) | {(2,n-2)}
    need((copy | tree) <= changed and not copy & tree, "overlap or nonedge")
    need(len(changed-copy-tree) == 2, "spares")
    inspect(tree, n, d, (b, c))
    return kind


def main():
    count = Counter()
    excluded = defaultdict(list)
    for n in range(7, 41):
        for d in range(2, n-4):
            for b in range(1, (n-3-d)//2+1):
                c = n-3-d-b
                kind = build(n, d, b, c)
                if kind is None:
                    excluded[n].append((d, b, c))
                else:
                    count[kind] += 1
    need(min(excluded) == 16 and excluded[16] == [(3,4,6)], "first exclusion")
    need(excluded[19] == [(3,4,9), (3,5,8), (4,5,7)], "order 19 exclusions")
    print("Through 40", dict(count))
    print("Excluded at 16 and 19", excluded[16], excluded[19])


if __name__ == "__main__":
    main()
