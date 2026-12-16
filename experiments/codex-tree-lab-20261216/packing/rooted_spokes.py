"""Exact small checks and construction for rooted-spokes.md. Python 3.9+."""

from itertools import combinations, product


def check(ok):
    if not ok:
        raise ArithmeticError("star extension failed")


def match(sets):
    """Find distinct representatives by alternating paths, or return None."""
    owner = {}

    def augment(i, tried):
        for v in sorted(sets[i]):
            if v in tried:
                continue
            tried.add(v)
            if v not in owner or augment(owner[v], tried):
                owner[v] = i
                return True
        return False

    for i in range(len(sets)):
        if not augment(i, set()):
            return None
    answer = [None] * len(sets)
    for v, i in owner.items():
        answer[i] = v
    check(len(owner) == len(sets))
    check(all(v in a for v, a in zip(answer, sets)))
    return answer


def robust(sizes):
    """Each block specifies (size of P,) or (size of P, size of R)."""
    k = sum(map(len, sizes))
    for t in range(k):
        packed = 0
        for a in sizes:
            packed += len(a) if sum(a) <= t else int(min(a) <= t)
        if packed > t:
            return False
    return True


def tilings(k):
    if not k:
        yield ()
    for d in (1, 2):
        if d <= k:
            for rest in tilings(k - d):
                yield (d,) + rest


def all_sizes(n, tiling):
    options = []
    i = 0
    for d in tiling:
        order = n - i - d
        omitted = () if d == 1 else (i + 1,)
        options.append([(a,) + omitted for a in range(1, order + 1)])
        i += d
    return product(*options)


def local_sets(labels, block):
    for p in combinations(labels, block[0]):
        if len(block) == 1:
            yield (p,)
        else:
            for r in combinations(labels.difference(p), block[1]):
                yield p, r


def exhaustive():
    """Check (1) against every label arrangement, no tree assumptions."""
    configurations = realizations = 0
    for n in range(3, 6):
        labels = set(range(n - 1))
        for k in range(1, n - 1):
            for tiling in tilings(k):
                for sizes in all_sizes(n, tiling):
                    universal = True
                    for layout in product(*(local_sets(labels, a) for a in sizes)):
                        sets = sum(layout, ())
                        brute = any(len(set(t)) == k for t in product(*sets))
                        check(brute == (match(sets) is not None))
                        universal &= brute
                        realizations += 1
                    check(robust(sizes) == universal)
                    if min(a[0] for a in sizes) >= len(tiling):
                        check(universal)
                    configurations += 1
    print("size tests", configurations, "arrangements", realizations)


def vertices(edges):
    return {v for edge in edges for v in edge}


def shape(edges, root):
    """Canonical signature of a tree with one root distinguished."""
    def walk(v, u):
        return tuple(sorted(walk(w, v) for e in edges if v in e
                            for w in e if w != v and w != u))
    return walk(root, None)


def create(n, old, plan):
    """old[m] is the list of edges of the m-vertex copy (m>=2).
    plan lists (block length d, allowed attachment labels) from largest down.
    Each set must lie in a single orbit of the corresponding old tree.
    """
    labels = set(range(n - 1))
    sets, moves = [], []
    i = 0
    for d, allowed in plan:
        check(d in (1, 2))
        m = n - i - d
        active = vertices(old[m])
        check(allowed and set(allowed) <= active)
        check(len({shape(old[m], p) for p in allowed}) == 1)
        sets.append(allowed)
        moves.append((m, d))
        if d == 2:
            sets.append(labels - active)
        i += d

    chosen = match(sets)
    if chosen is None:
        return None
    x = n - 1
    placed = dict(old)
    # Process from the largest order downward, freeing each next slot.
    cursor = 0
    for m, d in moves:
        row = placed.pop(m)
        check(m + d not in placed)
        placed[m + d] = row + [(x, p) for p in chosen[cursor:cursor+d]]
        cursor += d
    check(n - i not in placed)
    placed[n - i] = [(x, v) for v in labels.difference(chosen)]
    return placed


def verify(n, old, plan, placed):
    """Check old edges, restored rooted shapes and the exact partition."""
    check(set(placed) == set(range(2, n + 1)))
    unused = set(combinations(range(n), 2))
    for m, row in placed.items():
        check(len(row) == m - 1 and len(vertices(row)) == m)
        for edge in row:
            unused.remove(tuple(sorted(edge)))
    check(not unused)
    i = 0
    for d, allowed in plan:
        m = n - i - d
        check(set(old[m]) <= set(placed[m + d]))
        if d == 2:
            check(old[m + 1] == placed[m + 1])
        p = next(iter(allowed))
        template = old[m] + [(p, -1)] + ([(-1, -2)] if d == 2 else [])
        check(shape(template, -1) == shape(placed[m + d], n - 1))
        i += d
    check(all(n - 1 in e for e in placed[n - i]))
    check(all(placed[m] == old[m] for m in range(2, n - i)))


def examples():
    count = 0
    for k in range(1, 11):
        n = 2 * k + 4
        old = {m: [(v, m - 1) for v in range(m - 1)]
               for m in range(2, n)}
        for tiling in tilings(k):
            h = len(tiling)
            for align in (False, True):
                plan = []
                i = 0
                for d in tiling:
                    m = n - i - d
                    # Deliberately overlap all P sets or move them toward the holes.
                    first = 0 if align else m - 1 - h
                    plan.append((d, set(range(first, first + h))))
                    i += d
                placed = create(n, old, plan)
                check(placed is not None)
                verify(n, old, plan, placed)
                count += 1
    print("full extensions", count)


if __name__ == "__main__":
    exhaustive()
    examples()
