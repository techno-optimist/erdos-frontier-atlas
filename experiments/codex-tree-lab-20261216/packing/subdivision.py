"""Replays for full subdivisions. Uses only the sibling tree catalogue."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chain import neighbours, realize, check
from chain_check import key, catalogue


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def edge(i, j):
    require(i != j, 'loop')
    return min(i, j), max(i, j)


def full(tree):
    """Label original vertices 0 through m, then the m new vertices."""
    k = len(tree) + 1
    return [(x, k+i) for i, pair in enumerate(tree) for x in pair]


def odd():
    """All parent words through H_19. Keep the least cost per free tree."""
    for m in range(1, 10):
        best = {}
        words = 0
        for p in product(*(range(j) for j in range(1, m+1))):
            words += 1
            tree = [(i, j) for j, i in enumerate(p, 1)]
            shape = key(m+1, tree)
            cost = sum(p[j] not in (j, p[j-1]) for j in range(1, m))
            best[shape] = min(best.get(shape, m), cost)
        counts = Counter()
        for tree in catalogue(m+1):
            adj = neighbours(m+1, tree)
            core = {v for v, a in enumerate(adj) if len(a) >= 2}
            leaves = sum(sum(w in core for w in adj[v]) == 1 for v in core)
            least = max(0, leaves-2)
            counts[least] += 1
            require(best.pop(key(m+1, tree)) == least, 'minimum breaks')
            t = full(tree)
            pair = realize(2*m+1, t)
            require((pair is not None) == (least == 0), 'strict test')
            if pair is not None:
                check(2*m+1, t, pair)
        require(not best, 'unrecognized parent word')
        print('Odd', 2*m+1, 'words', words, 'by minimum breaks',
              sorted(counts.items()), flush=True)


def color(n, edges):
    """A bipartition of forbidden pairs on 1 through n, or None."""
    adj = neighbours(n+1, edges)
    side = {}
    for v in range(1, n+1):
        if v in side:
            continue
        side[v] = 0
        todo = [v]
        while todo:
            x = todo.pop()
            for y in adj[x]:
                if y not in side:
                    side[y] = 1-side[x]
                    todo.append(y)
                elif side[y] == side[x]:
                    return None
    return sorted(({i for i in side if side[i] == k} for k in (0, 1)),
                  key=len, reverse=True)


def rooted(adj, start):
    order = [start]
    parent = {start: None}
    for v in order:
        for w in adj[v]:
            if w != parent[v]:
                parent[w] = v
                order.append(w)
    return order, parent


def order_against(tree, forbidden):
    """An increasing labeling, smallest rank 0, avoiding forbidden pairs."""
    n = len(tree)
    require(len(forbidden) <= n, 'too many edges')
    A, B = color(n, forbidden)
    a, b = len(A), len(B)
    adj = neighbours(n+1, tree)
    order, parent = rooted(adj, 0)
    sizes = [1]*(n+1)
    for y in reversed(order):
        if sizes[y] > b:
            break
        sizes[parent[y]] += sizes[y]

    order, parent = rooted(adj, y)
    branches = {v: [v] for v in adj[y]}
    first = {v: v for v in adj[y]}
    for v in order[1:]:
        if parent[v] != y:
            first[v] = first[parent[v]]
            branches[first[v]].append(v)

    groups = [[], [], []]
    C, D, E = groups
    for branch in sorted(branches.values(), key=len, reverse=True):
        if len(C) + len(branch) <= a:
            C.extend(branch)
        elif not E:
            E.extend(branch)
        else:
            D.extend(branch)
    require(len(C) <= a and len(D) <= b and len(E) <= min(len(C), b),
            'group sizes')
    graph = neighbours(n+1, forbidden)
    low = set(sorted(A, key=lambda u: len(graph[u]))[:a-len(C)])
    used = {w for u in low for w in graph[u]}
    free = set(sorted(B-used)[:len(E)-len(low)])
    blocks = [A-low, B-free, low | free]
    rank = {y: 0}
    for group, block in zip(groups, blocks):
        require(len(group) == len(block), 'block sizes')
        rank.update(zip(group, sorted(block)))
    require(sorted(rank.values()) == list(range(n+1)), 'rank permutation')
    for v in order[1:]:
        require(rank[parent[v]] < rank[v], 'rank direction')
    for branch in branches.values():
        labels = {rank[v] for v in branch}
        require(all(u not in labels or v not in labels for u, v in forbidden),
                'dependent branch')
    return rank


def bipartite():
    """Small exhaustive check, including bipartite graphs with cycles."""
    for n in range(1, 6):
        pairs = list(combinations(range(1, n+1), 2))
        trees = catalogue(n+1)
        count = cyclic = 0
        for k in range(n+1):
            for edges in combinations(pairs, k):
                sides = color(n, edges)
                if sides is None:
                    continue
                count += 1
                cyclic += k == n
                for tree in trees:
                    order_against(tree, edges)
        print('Forbidden vertices', n, 'graphs', count, 'with n edges', cyclic,
              'tree tests', count*len(trees), flush=True)


def place(tree, rank, marked):
    """Physical vertices for the augmented subdivision. Centers 0..t."""
    t = len(tree)
    x = list(range(t+1, 2*t+2))
    adj = neighbours(t+1, tree)
    root = next(v for v in rank if rank[v] == 0)
    order, parent = rooted(adj, root)
    path = set()
    v = marked
    while v is not None:
        path.add(v)
        v = parent[v]

    label = [rank[v] if v in path else x[rank[v]] for v in range(t+1)]
    for a, b in tree:
        i, j = (a, b) if parent[b] == a else (b, a)
        label.append(x[rank[i]] if j in path else rank[j])
    label.append(x[rank[marked]])
    return label


def host(t, forbidden):
    """One extra exterior label in the rows with a forbidden pair."""
    out = set(combinations(range(t+1), 2))
    blocked = dict((j, i) for i, j in forbidden)
    for j in range(t+1):
        for i in range(j+1):
            x = 2*t+2 if blocked.get(j) == i else t+1+i
            out.add((j, x))
    require(len(out) == (t+1)**2, 'host size')
    return out


def verify(tree, marked, image, graph):
    t = len(tree)
    target = full(tree) + [(marked, 2*t+1)]
    require(len(image) == len(set(image)) == 2*t+2, 'injection')
    placed = {edge(image[i], image[j]) for i, j in target}
    require(placed <= graph and len(placed) == 2*t+1, 'placement')
    remainder = graph - placed

    # Independently peel the stars in actual physical labels.
    for j in range(t, 0, -1):
        star = {e for e in remainder if j in e}
        require(len(star) == 2*j-1, 'wrong star')
        remainder -= star
    require(not remainder, 'leftover edges')


def even():
    for t in range(1, 7):
        trees = catalogue(t+1)
        count = 0
        for word in product(*(range(j) for j in range(1, t+1))):
            forbidden = [(i, j) for j, i in enumerate(word, 1) if i]
            graph = host(t, forbidden)
            for tree in trees:
                rank = order_against(tree, forbidden)
                for mark in range(t+1):
                    image = place(tree, rank, mark)
                    verify(tree, mark, image, graph)
                    count += 1
        print('Even', 2*t+2, 'marked placements', count, flush=True)

    # Repeated label and missing direct edge must be rejected.
    broken = image[:-1] + image[:1]
    hole = graph - {edge(image[mark], image[-1])}
    for bad_image, bad_graph in ((broken, graph), (image, hole)):
        try:
            verify(tree, mark, bad_image, bad_graph)
        except ValueError:
            continue
        raise ArithmeticError('damaged partition accepted')
    print('Both damaged partitions rejected.')


if __name__ == '__main__':
    odd()
    bipartite()
    even()
