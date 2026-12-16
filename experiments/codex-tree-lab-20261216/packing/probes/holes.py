"""Online packing among ordinary and subdivided stars, as in HOLES.md.

The tree F is specified by parents, starting with -1 at its root. Ranks
here are zero-based. Rank t is the fresh hub and all parents have higher
ranks than their children. None denotes an ordinary star.
"""
from itertools import product
from random import Random


def require(ok, why):
    if not ok:
        raise ValueError(why)


def profile(parent, d):
    """Return active levels in decreasing depth, and the spare slots needed."""
    require(parent[0] == -1, 'root')
    levels = [[0]]
    depth = [0]
    children = [[] for _ in parent]
    for v, u in enumerate(parent[1:], 1):
        require(u in range(v), 'parent')
        children[u].append(v)
        k = depth[u]+1
        depth.append(k)
        if len(levels) <= k:
            levels.append([])
        levels[k].append(v)
    leaves = [v for v in children[0] if not children[v]]
    if len(levels) > 1:
        levels[1] = [v for v in levels[1] if children[v]]
    blocks = []
    for level in levels[:0:-1]:
        level.sort(key=lambda v: -len(children[v]))
        width = max([len(level)]+[d*len(children[v])+i+1
                                  for i, v in enumerate(level)])
        blocks.append((level, width))
    return children, leaves, blocks


def rank_tree(parent, d, forbidden):
    """Return the increasing parent array for a rooted tree."""
    children, leaves, blocks = profile(parent, d)
    t = len(parent)-1
    require(sum(width for _, width in blocks) <= t, 'too few short arms')
    rank = [t]*(t+1)
    start = 0
    unused = []
    for level, width in blocks:
        free = set(range(start, start+width))
        for v in level:
            banned = set().union(*(forbidden[rank[w]] for w in children[v]))
            choices = free-banned
            require(choices, 'no admissible rank')
            rank[v] = min(choices)
            free.remove(rank[v])
        unused.extend(sorted(free))
        start += width
    unused.extend(range(start, t))
    require(len(unused) == len(leaves), 'slack')
    for v, i in zip(leaves, unused):
        rank[v] = i
    answer = [None]*t
    for v in range(1, t+1):
        answer[rank[v]] = rank[parent[v]]
    return answer


def forest_colors(graph):
    """Bipartition. The caller supplies a forest in arbitrary vertex order."""
    color = {}
    for start in range(len(graph)):
        if start in color:
            continue
        todo = [(start, -1)]
        color[start] = 0
        while todo:
            v, prev = todo.pop()
            for w in graph[v]:
                if w == prev:
                    continue
                require(w not in color, 'forbidden graph is not a forest')
                color[w] = 1-color[v]
                todo.append((w, v))
    sides = [{i for i, c in color.items() if c == k} for k in range(2)]
    return sorted(sides, key=len)


def adjacency(parent):
    adj = [[] for _ in parent]
    for v, u in enumerate(parent[1:], 1):
        require(u in range(v), 'parent')
        adj[u].append(v)
        adj[v].append(u)
    return adj


def branches(parent, root):
    """Components in an order with every vertex preceded by its parent."""
    graph = adjacency(parent)
    out = []
    for start in graph[root]:
        part = [(start, root)]
        for v, u in part:
            part.extend((w, v) for w in graph[v] if w != u)
        out.append(part)
    return out


def assign(parts, groups, root, graph):
    """Give each component a set of independent ranks, largest first."""
    t = len(graph)
    ranks = [None]*(t+1)
    ranks[root] = t
    for part, group in zip(parts, groups):
        require(len(part) == len(group), 'wrong component size')
        require(all(graph[x].isdisjoint(group) for x in group),
                'component is not independent')
        for (v, _), rank in zip(part, sorted(group, reverse=True)):
            ranks[v] = rank
    require(sorted(ranks) == list(range(t+1)), 'rank map')
    out = [None]*t
    for part in parts:
        for v, u in part:
            out[ranks[v]] = ranks[u]
    return out


def order_forest(parent, graph, prescribed=False):
    """Put any F on a forest of forbidden ranks plus a fresh top rank.

    If prescribed is true keep the supplied root. Then the sufficient
    condition on small components may fail, and we return None in that case.
    """
    small, big = forest_colors(graph)
    b = len(small)
    root = 0
    if not prescribed:
        sizes = [1]*len(parent)
        for v in range(len(parent)-1, 0, -1):
            sizes[parent[v]] += sizes[v]
        # Ancestors precede their descendants in the original parent array.
        root = max(v for v, size in enumerate(sizes) if size > b)
    parts = sorted(branches(parent, root), key=len)
    groups = [set() for _ in parts]
    total = 0
    for i, part in enumerate(parts):
        width = len(part)
        if total < b < total+width:
            if width > b:
                require(prescribed, 'straddling component too large')
                return None
            need_b = b-total
            need_a = width-need_b
            # A balanced bipartite forest has an A vertex of degree <= 1.
            left, right = set(sorted(big)[:b]), small.copy()
            for _ in range(need_a):
                x = next(x for x in sorted(left)
                         if len(graph[x] & right) <= 1)
                left.remove(x)
                groups[i].add(x)
                right.remove(min(graph[x] & right or right))
            groups[i].update(sorted(right)[:need_b])
            small.difference_update(groups[i])
            big.difference_update(groups[i])
            break
        total += width
    for part, group in zip(parts, groups):
        if not group:
            source = small if small else big
            group.update(sorted(source)[:len(part)])
            source.difference_update(group)
    return assign(parts, groups, root, graph)


def rank_graph(forbidden):
    graph = [set() for _ in forbidden]
    for i, blocked in enumerate(forbidden):
        for j in blocked:
            require(i < j < len(graph), 'invalid forbidden rank')
            graph[i].add(j)
            graph[j].add(i)
    return graph


def order_colors(parent, forbidden, d):
    """Try the largest remaining color class for each whole branch."""
    graph = rank_graph(forbidden)
    classes = [set() for _ in range(d+1)]
    for i in reversed(range(len(graph))):
        next(group for group in classes if group.isdisjoint(graph[i])).add(i)
    parts = sorted(branches(parent, 0), key=len, reverse=True)
    groups = []
    for part in parts:
        source = max(classes, key=len)
        if len(source) < len(part):
            return None
        groups.append(set(sorted(source)[:len(part)]))
        source.difference_update(groups[-1])
    return assign(parts, groups, 0, graph)


def small_fixed_root(parent, forbidden):
    """Finite fallback in CENTROID.md. Preserve the supplied root."""
    t = len(parent)-1
    sizes = [len(part) for part in branches(parent, 0)]
    if t > 15 or 1 not in sizes or 2*max(sizes) > t+1:
        return None
    children = [[] for _ in parent]
    for v in range(t, 0, -1):
        children[parent[v]].append(tuple(sorted(children[v])))
    answer = [None]*t

    def visit(i, fringe):
        if i < 0:
            return True
        for p, shape in sorted(set(fringe)):
            if p in forbidden[i]:
                continue
            rest = fringe.copy()
            rest.remove((p, shape))
            rest.extend((i, child) for child in shape)
            answer[i] = p
            if visit(i-1, rest):
                return True
        return False

    require(visit(t-1, [(t, x) for x in children[0]]), 'fixed-root search')
    return answer


def shape(parent):
    """Canonical unrooted shape, independent of the chosen role of the hub."""
    n = len(parent)
    adj = [set() for _ in parent]
    for v, u in enumerate(parent[1:], 1):
        require(u in range(n) and u != v, 'bad edge')
        adj[u].add(v)
        adj[v].add(u)
    labels = [[] for _ in parent]
    alive = set(range(n))
    while len(alive) > 2:
        leaves = [v for v in alive if len(adj[v]) == 1]
        require(leaves, 'cycle detected')
        for v in leaves:
            u = next(iter(adj[v]))
            adj[u].remove(v)
            labels[u].append('('+''.join(sorted(labels[v]))+')')
            alive.remove(v)
    return sorted(''.join(sorted(labels[v])) for v in alive)


def check_rank(parent, p, forbidden):
    """Reconstruct F from ranks, reversing the order so its root is first."""
    t = len(p)
    require(all(i < v <= t and v not in forbidden[i] for i, v in enumerate(p)),
            'forbidden edge')
    restored = [-1]+[t-v for v in reversed(p)]
    require(shape(restored) == shape(parent), 'different projected tree')


def spider(t, m):
    return [-1]+[0]*(t-m)+list(range(1, m+1))


class Half:
    def __init__(self, n):
        self.delta = 1-n % 2
        t = (n-1)//2
        self.c = list(range(t+self.delta))
        self.h = len(self.c)
        self.z = list(range(n-1, self.h, -1))
        self.rows = [set(self.z[i:]) for i in range(t)]
        self.d = 0

    def move(self, request):
        t = len(self.rows)
        require(len(self.z) == t+self.d and len(self.c) == t+self.delta,
                'dimensions')
        for i, row in enumerate(self.rows):
            require(len(row) == t-i and row <= set(self.z[i:]), 'suffix error')
        if request is None:
            row = self.rows.pop(0) if t else set()
            center = self.c.pop(0)
            self.z = self.z[1:]
            return [(center, v) for v in self.c+[self.h]+sorted(row)]
        require(len(request) == t+1, 'size')
        special = any(request[1:])
        x = [None]*t
        seen = set()
        for i in range(t-1, -1, -1):
            row = self.rows[i]
            x[i] = self.z[i] if self.z[i] in row else min(row-seen)
            seen.add(x[i])
        forbidden = [{b for b in range(i+1, t) if x[b] not in row}
                     for i, row in enumerate(self.rows)]
        require(all(len(f) <= self.d for f in forbidden), 'too many holes')
        p = None
        if self.d == 1 and special:
            p = order_forest(request, rank_graph(forbidden), bool(self.delta))
        if p is None:
            _, _, blocks = profile(request, self.d)
            if sum(width for _, width in blocks) <= t:
                p = rank_tree(request, self.d, forbidden)
            else:
                p = order_colors(request, forbidden, self.d)
                if p is None and self.d == 1:
                    p = small_fixed_root(request, forbidden)
                require(p is not None, 'outside the supported cases')
        check_rank(request, p, forbidden)
        edges = []
        x.append(self.h)
        for i, b in enumerate(p):
            edges.extend(((self.c[i], x[i]), (self.c[i], x[b])))
            self.rows[i].add(self.h)
            self.rows[i].remove(x[i])
            self.rows[i].remove(x[b])
        if self.delta:
            edges.append((self.c[-1], self.h))
        if t:
            require(not self.rows.pop(), 'last row left over')
        self.z = self.z[1:]+([self.h] if special else [])
        self.d += int(special)
        self.h = self.c.pop()
        return edges


def replay(n, requests):
    state = Half(n)
    remaining = {(i, j) for i in range(n) for j in range(i+1, n-i)}
    for step, request in enumerate(requests):
        order = n-2*step
        edges = state.move(request)
        vertices = sorted({v for e in edges for v in e})
        require(len(edges) == order-1 and len(vertices) == order, 'tree size')
        image = {v: i for i, v in enumerate(vertices)}
        adj = [[] for _ in vertices]
        for u, v in edges:
            remaining.remove((min(u, v), max(u, v)))
            adj[image[u]].append(image[v])
            adj[image[v]].append(image[u])
        original = [-2]*order
        original[0] = -1
        todo = [0]
        while todo:
            u = todo.pop()
            for v in adj[u]:
                if original[v] == -2:
                    original[v] = u
                    todo.append(v)
        require(-2 not in original, 'disconnected')
        if request is None:
            expected = [-1]+[0]*(order-1)
        else:
            t = len(request)-1
            expected = ([-1]+list(range(t+1, 2*t+1))+
                        request[1:]+[0]*state.delta)
        require(shape(original) == shape(expected), 'wrong tree')
    require(not remaining, 'incomplete')
    return state.d


def samples(n, rng, second):
    d = 0
    for step, order in enumerate(range(n, 1, -2)):
        t = (order-1)//2
        if step in (0, 2) or step % 13 == 7:
            yield None
            continue
        if step == 3 or step % 13 == 9 or not t:
            yield [-1]+[0]*t
            continue
        if d == 0:
            p = [-1]+[rng.randrange(i) for i in range(1, t+1)]
        elif d == 1 and n % 2 and second == 'any':
            p = [-1]+[rng.randrange(i) for i in range(1, t+1)]
        elif d == 1 and n % 2 and second == 'path':
            p = [-1]+list(range(t))
        elif d == 1 and n % 2 and second == 'long' and t % 2 == 0:
            p = spider(t, t//2)
        elif step % 3 == 0:
            p = spider(t, max(0, (t-d)//2))
        elif step % 3 == 1:
            size = t//(d+1)
            p = [-1]+[rng.randrange(i) for i in range(1, size+1)]+[0]*(t-size)
        else:
            count = max(0, (t-2*d)//3)
            p = [-1]+[0]*(t-2*count)+list(range(1, count+1))
            p += list(range(t-2*count+1, t-count+1))
        if any(p[1:]):
            d += 1
        yield p


def main():
    rng = Random(743)
    counts = []
    for n, kind in ((360, ''), (361, 'any'), (361, 'path'), (361, 'long')):
        counts.append(replay(n, samples(n, rng, kind)))
    paths = longs = 0
    for t in range(2, 10):
        for f in product(*(range(i+1, t) for i in range(t-1))):
            forbidden = [{j} for j in f]+[set()]
            request = [-1]+list(range(t))
            check_rank(request, order_forest(request, rank_graph(forbidden)), forbidden)
            paths += 1
            if t % 2 == 0:
                request = spider(t, t//2)
                check_rank(request, order_forest(request, rank_graph(forbidden)), forbidden)
                longs += 1
    # The shape can be packed outside the block rule, but its proposed
    # block schedule exceeds the advertised bound.
    try:
        rank_tree(spider(4, 2), 1, [set() for _ in range(4)])
    except ValueError:
        pass
    else:
        raise ArithmeticError('slack control missed')
    # The two equal branches can require an internal forbidden pair
    # to be avoided rather than an independent color class.
    f = [{9+i//3} for i in range(9)]+[{12} for _ in range(3)]+[set()]
    sample = [-1, 0, 0, 2, 3, 4, 5, 6, 0, 8, 9, 10, 11, 12]
    check_rank(sample, small_fixed_root(sample, f), f)
    print('exception counts', counts, 'path checks', paths, 'long checks', longs)


if __name__ == '__main__':
    main()
