"""Separate checks of the forest ordering lemma and the color criterion."""
from itertools import combinations, product
from pathlib import Path
from runpy import run_path


operations = run_path(str(Path(__file__).with_name("holes.py")))
order_forest = operations['order_forest']
order_colors = operations['order_colors']


def graph(n, edges):
    adj = [set() for _ in range(n)]
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    return adj


def code(tree, root=None):
    """An unrooted shape is the least rooted tuple among all root choices."""
    def visit(v, parent):
        return tuple(sorted(visit(w, v) for w in tree[v] if w != parent))

    if root is None:
        return min(visit(v, None) for v in range(len(tree)))
    return visit(root, None)


def trees(t, rooted=False):
    """One parent array for each t-edge tree, by attaching a leaf."""
    current = {(): [-1]}
    for i in range(1, t+1):
        following = {}
        for parent in current.values():
            for u in range(i):
                p = parent+[u]
                edges = [(v, w) for v, w in enumerate(p) if v]
                following[code(graph(i+1, edges), 0 if rooted else None)] = p
        current = following
    return current


def forests(t):
    """Every edge subset of K_t with at most t-1 edges, filtering cycles."""
    pairs = list(combinations(range(t), 2))
    for size in range(t):
        for edges in combinations(pairs, size):
            part = list(range(t))
            for u, v in edges:
                if part[u] == part[v]:
                    break
                part = [part[u] if k == part[v] else k for k in part]
            else:
                yield graph(t, edges)


def increasing(t):
    for choices in product(*(range(i+1, t) for i in range(t-1))):
        yield graph(t, enumerate(choices))


def verify(expected, blocked, parent, rooted=False):
    """Check actual edges, then the stronger whole-branch independence."""
    t = len(blocked)
    if len(parent) != t or any(not i < j <= t for i, j in enumerate(parent)):
        raise ValueError('unusable rank order')
    tree = graph(t+1, enumerate(parent))
    if code(tree, t if rooted else None) != expected:
        raise ValueError('tree shape')
    part = [None]*t
    for i in range(t-1, -1, -1):
        j = parent[i]
        part[i] = i if j == t else part[j]
    if any(part[i] == part[j] for i in range(t) for j in blocked[i]):
        raise ValueError('same branch')


def partitions(n, low=1):
    if not n:
        yield ()
    for i in range(low, n+1):
        for tail in partitions(n-i, i):
            yield (i,)+tail


def spider(parts):
    parent = [-1]
    for size in parts:
        parent.append(0)
        for _ in range(size-1):
            parent.append(len(parent)-1)
    return parent


def color_cases():
    """Realize every color capacity partition via descending first-fit."""
    count = 0
    for t in range(1, 14):
        options = list(partitions(t))
        for d in range(1, 5):
            for sizes in options:
                if any(sum(sizes[:i]) < d*(s-1) for i, s in enumerate(sizes)):
                    continue
                request = spider(sizes)
                edges = [(i, j) for i, j in enumerate(request) if i]
                expected = code(graph(t+1, edges), 0)
                for caps in options:
                    if len(caps) > d+1:
                        continue
                    reps, blocked = [], []
                    for capacity in caps:
                        blocked.extend(set(reps) for _ in range(capacity))
                        reps.append(t-len(blocked))
                    blocked.reverse()
                    adj = graph(t, ((i, j) for i, row in enumerate(blocked)
                                    for j in row))
                    answer = order_colors(request, blocked, d)
                    verify(expected, adj, answer, rooted=True)
                    count += 1
    return count


def main():
    arbitrary = ordered = anchored = 0
    for t in range(1, 9):
        requests = trees(t)
        rooted = trees(t, True) if t <= 5 else {}
        for blocked in forests(t) if t <= 6 else increasing(t):
            for expected, p in requests.items():
                verify(expected, blocked, order_forest(p, blocked))
                if t <= 6:
                    arbitrary += 1
                else:
                    ordered += 1
            for expected, p in rooted.items():
                fixed = order_forest(p, blocked, True)
                if fixed is not None:
                    verify(expected, blocked, fixed, rooted=True)
                    anchored += 1
    if order_forest([-1, 0, 1], [{1}, {0}], True) is not None:
        raise ValueError('fixed-root limit')
    print('forest', arbitrary, 'ordered', ordered, 'fixed root', anchored,
          'color capacities', color_cases())


if __name__ == '__main__':
    main()
