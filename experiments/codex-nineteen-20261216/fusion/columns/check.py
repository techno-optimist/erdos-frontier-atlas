"""Transposing labels in a star restoration. Python 3.9+, standard library."""
from collections import Counter
from itertools import combinations, permutations


V = set(range(19))
A = V - {0, 10, 18}
K = set(combinations(sorted(V), 2))
PATHS = (
    (18, 10),
    (9, 2, 10),
    (8, 14, 15, 18),
    (9, 1, 3, 4, 10),
    (10, 12, 17, 8, 16, 18),
    (9, 6, 8, 3, 2, 5, 10),
    (18, 9, 14, 16, 15, 13, 17, 10),
    (10, 1, 4, 2, 7, 6, 3, 5, 9),
    (10, 13, 16, 11, 17, 15, 12, 14, 18, 8),
    (10, 3, 7, 5, 11, 2, 1, 6, 4, 8, 9),
    (8, 15, 9, 13, 14, 10, 11, 12, 16, 7, 17, 18),
    (10, 6, 11, 4, 5, 12, 2, 8, 7, 1, 13, 3, 9),
    (8, 13, 12, 7, 14, 6, 15, 11, 18, 5, 16, 17, 9, 10),
    (9, 7, 11, 3, 15, 1, 12, 6, 2, 14, 4, 13, 5, 8, 10),
    (8, 12, 9, 11, 14, 5, 15, 7, 13, 6, 17, 4, 18, 3, 16, 10),
)


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def edge(u, v):
    return min(u, v), max(u, v)


def tree(g, n):
    vs = {u for e in g for u in e}
    require(len(vs) == n and len(g) == n-1, "tree size")
    seen = {min(vs)}
    for _ in range(n):
        for a, b in g:
            if a in seen or b in seen:
                seen.update((a, b))
    require(seen == vs, "disconnected")


def start():
    paths = {}
    for k, p in enumerate(PATHS, 2):
        require(len(set(p)) == len(p) == k, "path size")
        paths[k] = {edge(i, j) for i, j in zip(p, p[1:])}
        require(all(i and (i+j < 19) == bool(k % 2)
                    for i, j in paths[k]), "path in wrong half")
    used = set().union(*paths.values())
    require(used <= K and len(used) == 120, "path overlap")
    even = {(i, j) for i, j in K-used if i+j >= 19}
    odd = {(i, j) for i, j in K-used if i and i+j < 19}
    tree(even, 18)
    tree(odd, 17)
    g = {**paths, 17: {(0, i) for i in A}, 18: even,
         19: odd | {(0, 10), (0, 18)}}
    for k in g:
        tree(g[k], k)
    require(Counter(e for f in g.values() for e in f) == Counter(K),
            "initial partition")
    return g


def around(g, v):
    return {u for u in V if edge(u, v) in g}


def options(g, h, large):
    # Each choice must decrease the degree at h by exactly three.
    # The only possible large donor here is forced if specified.
    # Each moved donor takes the old neighbours of h as neighbours of 0.
    available = [k for k in range(2, 17) if around(g[k], h)]
    initial = (large,) if large else ()
    need = 3 + sum(len(around(g[k], 0)) - len(around(g[k], h))
                   for k in initial)
    for n in range(need+1):
        for s in combinations(available, n):
            if sum(len(around(g[k], h)) for k in s) == need:
                picked = set(initial + s)
                to = set().union(*(around(g[k], h) for k in picked))
                yield picked, to


def join(rows, used, spokes):
    if not rows:
        return 1
    return sum(join(rows[1:], used | donors, spokes | targets)
               for donors, targets in rows[0]
               if not used & donors and not spokes & targets)


def obstruction(g):
    endpoints = {u for p in PATHS for u in (p[0], p[-1])} & A
    require(endpoints == {8, 9}, "endpoint set")
    # Parity forces hubs 8 and 9, with each other hub using one large donor.
    table = {(v, k): list(options(g, v, k))
             for v in A for k in ((0,) if v in endpoints else (18, 19))}
    counts = [0, 0, 0, 0]
    for r, s in permutations(sorted(A-endpoints), 2):
        hubs = endpoints | {r, s}
        counts[0] += 1
        rows = [table[8, 0], table[9, 0], table[r, 18], table[s, 19]]
        if not all(rows):
            continue
        counts[1] += 1
        rows = [[(d, t) for d, t in row if not t & hubs] for row in rows]
        if not all(rows):
            continue
        counts[2] += 1
        counts[3] += join(sorted(rows, key=len), set(), set())
    print("Ordered pairs, degree test, hub avoidance, joint choices", counts)
    require(counts[-1] == 0, "a candidate survived")
    return counts


ONE = (
    (3, (5, 18), (1, 4, 17)),
    (8, (4, 14, 16), (12, 13, 14)),
    (9, (3, 9, 15), (2, 5, 7)),
    (15, (8, 14), (6, 11, 16)),
)
TWO = (
    (8, (12, 14, 16), (12, 13, 15)),
    (9, (5, 13, 15), (1, 3, 7)),
    (2, (9, 15), (4, 6, 14)),
    (16, (10, 14), (5, 11, 17)),
)


def replay(g, steps, frozen):
    # Each entire donor undergoes only permutations, preserving its shape.
    cur = dict(g)
    used = Counter()
    available = set(A)
    for v, donors, moved in steps:
        require(len(set(moved)) == len(moved) == 3 and v not in moved and
                set(moved) | {v} <= available, "branch labels")
        available -= set(moved) | {v}
        flip = {0: v, v: 0}
        for k in donors:
            require(k != 17 and k not in frozen, "donor forbidden")
            used[k] += 1
            cur[k] = {edge(flip.get(i, i), flip.get(j, j)) for i, j in cur[k]}
        cur[17] = (cur[17] - {(0, j) for j in moved}) | {edge(v, j) for j in moved}
        for k in cur:
            tree(cur[k], k)
        require(Counter(e for f in cur.values() for e in f) == Counter(K),
                "edge partition after exchange")
    require(not available, "unfinished")
    return sum(used.values()) - len(used)


def main():
    g = start()
    obstruction(g)
    for steps, frozen, want in ((ONE, {19}, 1), (TWO, {18, 19}, 2)):
        require(replay(g, steps, frozen) == want, "repeat count")
        v, donors, leaves = steps[-1]
        damaged = (*steps[:-1], (v, donors[:-1], leaves))
        try:
            replay(g, damaged, frozen)
        except ValueError as exc:
            require(str(exc) == "edge partition after exchange", "control reason")
        else:
            raise ValueError("accepted omitted transposition")
    print("Both four-step trades and both negative controls pass.")


if __name__ == "__main__":
    main()
