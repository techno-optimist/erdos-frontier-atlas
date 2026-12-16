"""Check the exchanges in arms.md. Standard library, Python 3.9+."""

from collections import Counter
from functools import lru_cache
from itertools import combinations

OLD = set(range(17))
X = 17


def check(ok):
    if not ok:
        raise ArithmeticError("invalid arm exchange")


def edge(a, b):
    check(a != b)
    return min(a, b), max(a, b)


def path(*labels):
    return frozenset(edge(u, v) for u, v in zip(labels, labels[1:]))


def star(center, leaves):
    return frozenset(edge(center, v) for v in leaves)


def adjacency(tree):
    adj = {}
    for a, b in tree:
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    return adj


def rooted(adj, root):
    seen = set()

    def code(v, parent):
        check(v not in seen)
        seen.add(v)
        return tuple(sorted(code(u, v) for u in adj[v] if u != parent))

    answer = code(root, None)
    check(len(seen) == len(adj))
    return answer


@lru_cache(None)
def shape(tree):
    adj = adjacency(tree)
    return min(rooted(adj, v) for v in adj)


def union(trees):
    used = set()
    for tree in trees:
        check(used.isdisjoint(tree))
        used.update(tree)
    return used


# Independent representatives of the four targets, rooted at X.
TARGET = {
    "one": star(X, range(15)) | path(0, 15),
    "two": star(X, range(14)) | path(0, 14) | path(1, 15),
    "long": star(X, range(14)) | path(0, 14, 15),
    "fork": star(X, range(14)) | path(14, 0, 15),
}
TARGET = {key: rooted(adjacency(t), X) for key, t in TARGET.items()}
check(len(set(TARGET.values())) == 4)


def exercise(donors, w):
    check(sorted(map(len, donors)) == list(range(2, 16, 2)))
    check(all(set(adjacency(t)) <= OLD for t in donors))
    spokes = star(X, OLD - {w})
    before = union(donors + [spokes])
    counts = Counter()

    def exchange(target, rule, *moves):
        after = donors.copy()
        large = spokes
        for i, taken, returned in moves:
            check(taken <= after[i] and returned <= large)
            after[i] = (after[i] - taken) | returned
            large = (large - returned) | taken
            check(shape(after[i]) == shape(donors[i]))
        check(union(after + [large]) == before)
        check(rooted(adjacency(large), X) == TARGET[target])
        counts[rule] += 1

    leaves = []
    for i, tree in enumerate(donors):
        adj = adjacency(tree)
        if len(adj) == 3:
            b = next(u for u in adj if len(adj[u]) == 2)
            for a in adj[b] - {w}:
                needed = set(adj) - {a, w}
                extras = OLD - set(adj) if w in adj else {None}
                for s in extras:
                    ends = needed | ({s} if s is not None else set())
                    exchange("long", "path" if s is None else "omit",
                             (i, tree, star(X, ends)))

        for y, neighbors in adj.items():
            if w == y or w in neighbors:
                continue
            if len(neighbors) == 2:
                exchange("fork", "degree2", (i, star(y, neighbors), star(X, neighbors)))
            if len(neighbors) != 1:
                continue
            p, = neighbors
            move = i, path(y, p), path(X, p)
            leaves.append((y, p, move))
            exchange("one", "single", move)
            for d in adj[p] - {y, w}:
                if len(adj[d]) == 2 and w not in adj[d]:
                    c, = adj[d] - {p}
                    exchange("two", "internal",
                             (i, path(y, p) | path(d, c), path(p, X, c)))

    for (b, p, first), (c, q, second) in combinations(leaves, 2):
        if first[0] == second[0]:
            continue
        if b == c:
            exchange("fork", "shared", first, second)
        if len({b, p, c, q}) == 4:
            exchange("two", "rainbow", first, second)
    check(counts["single"] and counts["path"] + counts["omit"])
    check(counts["internal"] + counts["rainbow"])
    check(counts["degree2"] + counts["shared"])
    return counts


def main():
    staircase = [star(i, range(i + 1, 17 - i)) for i in range(1, 8)]
    counts = Counter()
    for w in sorted(OLD):
        counts.update(exercise(staircase, w))

    # No two differently colored leaf edges avoiding 15 can be disjoint.
    rows = [
        path(15, 7, 4, 10, 8, 12, 5, 2, 6, 0, 11, 3, 9, 13, 16),
        path(15, 9, 6, 10, 14, 7, 12, 13, 0, 5, 8, 11, 16),
        path(15, 6, 3, 12, 9, 1, 8, 13, 2, 0, 16),
        path(15, 14, 6, 8, 3, 13, 1, 5, 16),
        path(15, 3, 4, 13, 11, 10, 16),
        path(15, 8, 7, 9, 16),
        path(15, 1, 16),
    ]
    for end in (path(15, 8, 7, 9, 16), path(15, 8, 7, 16, 9)):
        rows[-2] = end
        result = exercise(rows, 15)
        check(not result["rainbow"] and result["internal"])
        counts.update(result)
    check(len(counts) == 7)
    print("exchanges", sum(counts.values()), sorted(counts.items()))


if __name__ == "__main__":
    main()
