"""Enumerate the trees left after the sufficient conditions in middle.md.

With b branch vertices and l leaves, l >= b+2 by the degree sum.
When every terminal path has odd length at least three, n >= b+3l.
Suppress the degree-two vertices and then remove the leaves. This leaves
a core tree on b <= (n-6)//4 vertices. Generate every core using its
rooted types, assign lengths to internal edges, and complete the required
degrees with multisets of odd terminal paths. The least rooted encoding
over all core roots discards isomorphic repetitions.
"""
from pathlib import Path
import runpy

checks = runpy.run_path(str(Path(__file__).with_name("census.py")))
forests, obstruction = checks["forests"], checks["obstruction"]
find, ordinary = checks["find"], checks["ordinary"]


def cores(limit):
    smaller = []
    for k in range(1, limit+1):
        new = list(forests(k-1, smaller))
        smaller.extend((k, t) for t in new)
        seen = set()
        for t in new:
            adj = [[] for _ in range(k)]
            edges = []

            def build(tree, node):
                for child in tree:
                    v = len(edges)+1
                    edges.append((node,v))
                    adj[v].append(node)
                    adj[node].append(v)
                    build(child,v)

            build(t,0)

            def code(x,p):
                return tuple(sorted(code(y,x) for y in adj[x] if y!=p))
            key = min(code(x,-1) for x in range(k))
            if key not in seen:
                seen.add(key)
                yield adj, edges


def multiset(budget, need, first=3):
    if need <= 0:
        yield ()
    for d in range(first, budget+1, 2):
        for more in multiset(budget-d,need-1,d):
            yield (d,) + more


def cases(n):
    for adj, core in cores((n-6)//4):
        k = len(adj)
        paths = [()] * k
        length = {}
        minimum = [max(3-len(row),0) for row in adj]
        seen = set()

        def code(x,p):
            return paths[x], tuple(sorted((length[x,y], code(y,x))
                                           for y in adj[x] if y!=p))

        def decorate(i,surplus):
            if i == k:
                if surplus:
                    return
                key = min(code(x,-1) for x in range(k))
                if key not in seen:
                    seen.add(key)
                    yield key
                return
            for group in multiset(3*minimum[i]+surplus,minimum[i]):
                paths[i] = group
                yield from decorate(i+1,surplus+3*minimum[i]-sum(group))

        def expand(i,surplus):
            if i == len(core):
                yield from decorate(0,surplus)
                return
            x,y = core[i]
            for d in range(1,surplus+2):
                length[x,y] = length[y,x] = d
                yield from expand(i+1,surplus+1-d)

        yield from expand(0,n-k-3*sum(minimum))


def materialize(key):
    edges = []

    def path(v,d):
        for _ in range(d):
            edges.append((v,len(edges)+1))
            v = len(edges)
        return v

    def build(x, node):
        arms, children = node
        for d in arms:
            path(x,d)
        for length, child in children:
            build(path(x,length), child)

    build(0,key)
    return edges


def triangle(key):
    # An empty multiset sorts before every nonempty one. In the target
    # case the central branch vertex is therefore the canonical root.
    arms, children = key
    if arms or len(children) != 3:
        return False
    counts = []
    for d,(group,below) in children:
        if d != 1 or below:
            return False
        counts.append(len(group))
    return 2*max(counts) < sum(counts)


def investigate(n):
    total = bipartite = extra = 0
    for key in cases(n):
        total += 1
        tree = materialize(key)
        if len(tree) != n-1:
            raise ValueError("bad tree")
        failed = find(tree) is None
        first, second = obstruction(tree), triangle(key)
        if int(failed) != first + second:
            raise ValueError(("unpredicted result",n,key,failed))
        bipartite += first
        extra += second
        if failed:
            ordinary(tree)
    print(n, "candidates",total, "bipartition",bipartite,
          "triangle",extra,flush=True)
    return total,bipartite,extra


if __name__ == "__main__":
    for n, want in {
            10:(1,1,0), 12:(1,1,0), 14:(3,2,0), 16:(6,4,0),
            18:(12,6,0), 20:(25,11,0), 22:(59,22,1), 24:(135,43,1),
            26:(332,86,3), 28:(834,175,6), 30:(2144,356,12),
            32:(5611,738,21)}.items():
        if investigate(n) != want:
            raise ValueError(("wrong census",n))
