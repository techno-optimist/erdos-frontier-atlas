"""Check ordinary and common-leaf packings for odd three-arm spiders.
No files or third-party modules required. Python 3.9+.
"""
from itertools import combinations


def edge(x, y):
    return min(x, y), max(x, y)


def host(m):
    return {(x, y) for x, y in combinations(range(2*m), 2) if x + y < 2*m}


def spider(lengths):
    paths = []
    pos = 1
    for size in lengths:
        paths.append(list(range(pos, pos + size)))
        pos += size
    edges = {edge(u, v) for path in paths for u, v in zip([0] + path, path)}
    return paths, edges


def ordinary(lengths):
    paths, edges = spider(lengths)
    m = (sum(lengths) + 1)//2
    p = {0: m-3, paths[2][1]: m-1, paths[2][2]: m-2}
    next_label = 0
    for i, path in enumerate(paths):
        # Each pair has one clique vertex and its neighbor toward the tip.
        first = 1 if i < 2 else 3
        for j in reversed(range(first, len(path), 2)):
            p[path[j]] = next_label
            p[path[j+1]] = 2*m - 1 - next_label
            next_label += 1
        p[path[0]] = m + 2 - i
    if sorted(p.values()) != list(range(2*m)):
        raise ValueError('invalid permutation')
    remain = host(m)
    for u, v in edges:
        remain.remove(edge(p[u], p[v]))
    sizes = []
    for x in range(m):
        if x == m-3:
            continue
        star = {e for e in remain if x in e}
        sizes.append(len(star))
        remain.difference_update(star)
    if remain or sizes != list(range(2*m-3, 0, -2)):
        raise ValueError('wrong star sizes')
    return p


def assign_stars(remain, centers):
    """Try every order and every allocation of edges between centers."""
    if not centers:
        return not remain
    size = 2*len(centers) - 1
    for c in centers:
        others = centers - {c}
        required, optional = set(), []
        for e in remain:
            if c in e:
                if sum(e)-c in others:
                    optional.append(e)
                else:
                    required.add(e)
        extra = size - len(required)
        if 0 <= extra <= len(optional):
            for take in combinations(optional, extra):
                if assign_stars(remain - required - set(take), others):
                    return True
    return False


def common_leaf(lengths):
    """Enumerate the choice of independent set, leaf and clique ordering.

    Once the clique order is fixed, each vertex outside it can take any
    low rank from a threshold onward. Greedy matching is exact for these
    nested intervals. Its choice cannot affect the star assignment, since
    for every center both the clique edges and the number of edges to low
    vertices are already fixed.
    """
    paths, tree = spider(lengths)
    m = (sum(lengths) + 1)//2
    vertices = set(range(2*m))
    neigh = [set() for _ in vertices]
    for x, y in tree:
        neigh[x].add(y)
        neigh[y].add(x)
    tips = {path[-1] for path in paths}
    h = host(m)
    tests = 0
    for low_tuple in combinations(range(2*m), m):
        low = set(low_tuple)
        if any(neigh[x] & low for x in low):
            continue
        high = vertices - low
        for z in low & tips:
            w, = neigh[z]
            # The centers must be exactly high - {w}, since they take
            # all but one of the edges at z. Every low neighbor of w
            # in the host must therefore be its neighbor in the tree.
            fixed = m - len(neigh[w] & low)
            p = {}

            def visit():
                nonlocal tests
                t = len(p)
                if t == m:
                    tests += 1
                    image = dict(p)
                    image[z] = m
                    available = low - {z}
                    for rank in range(1, m):
                        v = min(available, key=lambda u: max(p[x] for x in neigh[u]))
                        if any(p[x] >= rank for x in neigh[v]):
                            raise ValueError('infeasible low matching')
                        image[v] = 2*m-rank
                        available.remove(v)
                    placed = {edge(image[u], image[v]) for u, v in tree}
                    if not placed <= h:
                        raise ValueError('missing host edge')
                    return assign_stars(h - placed, set(range(m)) - {fixed})
                if sum(neigh[x] <= p.keys() for x in low - {z}) < t:
                    return False
                choices = {w} if t == fixed else high - p.keys() - {w}
                for v in choices:
                    p[v] = t
                    if visit():
                        return True
                    del p[v]
                return False

            if visit():
                return True, tests
    return False, tests


def main():
    for n in range(10, 20, 2):
        for c in range(3, n//3+1, 2):
            for b in range(c, (n-c-1)//2+1, 2):
                arms = (n-1-b-c, b, c)
                ordinary(arms)
                exists, tested = common_leaf(arms)
                if exists:
                    raise ValueError(('common leaf', arms))
                print(n, *arms, 'ordinary yes, common leaf no, clique orders checked', tested)


if __name__ == '__main__':
    main()
