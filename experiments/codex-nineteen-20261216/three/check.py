"""Local arithmetic and labelled examples for the three-nonleaf proof.

Python 3.9+, standard library. No proof files are loaded or generated.
"""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def partitions(total, low=1):
    if total == 0:
        yield ()
    for x in range(low, total+1):
        for rest in partitions(total-x, x):
            yield (x, *rest)


def sums(weights):
    bits = 1
    for w in weights:
        bits |= bits << w
    return bits


def has(weights, target):
    return target >= 0 and bool((sums(weights) >> target) & 1)


def other(seq, j):
    return seq[:j] + seq[j+1:]


def cleaned(seq):
    return tuple(sorted(x for x in seq if x))


def first(seq, j):
    return cleaned((*other(seq, j), seq[j]-1))


def check_one(lists):
    # Multiplicities count in z, but a given star degree can occur only once.
    free = {2, 3, 4, 10}
    maxima, counts = [], []
    for a in range(2, 9):
        scores = []
        for seq in lists:
            F = {x for j, x in enumerate(seq)
                 if x >= 2 and not has(first(seq, j), a)}
            if F:
                z = sum(1 if x in F else -max(0, x-2) for x in seq)
                scores.append(len(seq) + z + len(F-free))
        maxima.append(max(scores))
        counts.append(len(scores))
    need(maxima == [9]*7, "one-edge inequality")
    need(counts == [63, 77, 62, 88, 64, 83, 105], "one-edge count")
    print("One edge, nonempty F", counts, "maxima", maxima)


def check_supply(lists):
    trials = 0
    for seq in lists:
        if len(seq) < 9:
            continue
        for m in range(2, 6):
            for j, d in enumerate(seq):
                if d > m:
                    continue
                exception = (d == 1 and m % 2 == 0 and seq == (1,) + (2,)*8)
                need(has(other(seq, j), m-d) != exception, "supply")
                trials += 1
    print("Supply tests", trials)


# (m, a, starting incidence threshold) -> missing-sum lists after all joins.
BAD = {
    (2, 3, 9): [], (2, 4, 9): [], (2, 5, 9): [], (2, 6, 9): [],
    (2, 7, 9): [(1,)*6 + (9,)],
    (3, 4, 9): [],
    (3, 5, 9): [(2,)*7, (2,)*5 + (4,)],
    (3, 6, 9): [(1,)*5 + (9,)],
    (4, 5, 9): [(1,)*4 + (9,), (1, 3, 3, 3, 3)],
    (3, 7, 10): [(1,)*6 + (8,), (2,)*7],
    (4, 6, 10): [(1,)*5 + (8,)],
    (5, 6, 11): [(1,)*5 + (7,)],
    (3, 7, 9): [(1,)*6 + (8,), (1,)*5 + (9,), (1,)*4 + (2, 8),
                 (2,)*7, (2,)*5 + (4,)],
    (4, 6, 9): [(1,)*5 + (8,), (1,)*4 + (9,), (1, 1, 1, 2, 8)],
}


@lru_cache(None)
def endings(seq, left):
    # After paying one unit, either leave that group alone or merge it
    # with any other positive group. This permits more than real loans.
    if not left:
        return frozenset((seq,))
    out = set()
    for i, x in enumerate(seq):
        rest = other(seq, i)
        out.update(endings(first(seq, i), left-1))
        for j, y in enumerate(rest):
            combined = cleaned((*other(rest, j), x-1+y))
            out.update(endings(combined, left-1))
    return frozenset(out)


def check_receivers(lists):
    trials = 0
    for (m, a, threshold), bad in BAD.items():
        actual = [p for p in partitions(17-m)
                  if len(p) >= threshold-m and not has(p, a)]
        need(sorted(actual) == sorted(bad), "missing-sum table")
        print((m, a, threshold), actual)
        if (m, a, threshold) in ((3, 7, 9), (4, 6, 9)):
            continue  # the choice among leaf donors in the proof matters here
        for seq in lists:
            if len(seq) < threshold:
                continue
            for j, d in enumerate(seq):
                trials += 1
                outcomes = endings(first(seq, j), m-1)
                if any(not has(p, a) for p in outcomes):
                    if (m, a) == (3, 5):
                        if len(seq) >= 10:
                            need(seq == (1,)*3 + (2,)*7 and d == 1, "exceptional receiver")
                        if max(seq) >= 4:
                            need(d == 1, "large entry")
                    else:
                        need(len(seq) == threshold and d == 1 and seq.count(1) >= 2,
                             "two-way test")
    print("Receiver tests including arbitrary joins", trials)


def check_rows():
    longest = {}
    for total in range(6, 11):
        bad = []
        for marked in range(1, total+1):
            for rest in partitions(total-marked):
                if not has(rest, 6) and not has(rest, 5-marked):
                    bad.append((marked, *rest))
        longest[total] = max(map(len, bad))
    need(list(longest.values()) == [3, 3, 3, 4, 5], "row bounds")
    caps = {}
    for i in range(1, 19):
        even = [j for j in range(1, 19) if i != j and i+j >= 19]
        odd = [j for j in range(1, 19) if i != j and i+j < 19]
        cap = 0
        for adj, j, bound, end in ((even, 12, 9, 11), (odd, 6, 8, 12)):
            if 7 <= i <= end:
                parity = j == 12
                large = {s for s in range(1, 19) if s != j and (s+j >= 19) == parity}
                need(len(large) == 11 and j in adj and set(adj)-{j} <= large, "row geometry")
                bound = longest[len(adj)]
            cap += min(len(adj), bound)
        caps[i] = cap
    need(max(caps.values()) == 14 and sum(min(10, n) for n in caps.values()) == 165,
         "incidence caps")
    # Apply the forest count to any one to four labels above the threshold.
    # In the exceptional case the two endpoints must have count 11.
    for h in range(1, 5):
        for counts in combinations_with_replacement(range(11, 15), h):
            for exception in (0, 1):
                if exception and counts.count(11) < 2:
                    continue
                q = h*(h-1)//2 - exception
                if q and max(counts) > 12:
                    continue  # each such vertex has a degree at least six
                forests = (q+h-2)//(h-1) if h > 1 else 0
                if 5*(q+forests) <= 17*h-sum(counts):
                    need(h < 4 and sum(counts)-10*h <= 4, "final surplus")
    print("Row bounds", longest, "label caps", list(caps.values()))


def check_arithmetic():
    lists = list(partitions(17))
    need(len(lists) == 297, "partition count")
    check_one(lists)
    check_supply(lists)
    check_receivers(lists)
    check_rows()
    for t in range(1, 19):
        need(t*(t-1)//2 + 44 + (2 if t <= 11 else 0) > 9*t, "support bound")
    for w in range(3, 19):
        need(w*(w-1) > 9*w-26, "internal edges")
    for h in range(2, 19):
        for epsilon in (0, 1):
            q = h*(h-1)//2 - epsilon
            upper = 8*h-8-3*(q+(q+h-2)//(h-1))
            for t in range(19-h):
                need(t > upper or (h-1-2*epsilon)*t < 8-h, "near-balanced bound")


def edge(i, j):
    need(i != j, "loop")
    return (min(i, j), max(i, j))


K19 = set(combinations(range(19), 2))
K18 = set(combinations(range(1, 19), 2))
DONORS = range(2, 19)


def graphs(trees, n):
    """Check the full labelled edge partition and recover every adjacency."""
    seen, adj = set(), {}
    for k in range(2, n+1):
        need(len(trees[k]) == k-1, "edge count")
        g = adj[k] = {}
        for i, j in trees[k]:
            e = edge(i, j)
            need(e not in seen, "duplicate edge")
            seen.add(e)
            g.setdefault(i, set()).add(j)
            g.setdefault(j, set()).add(i)
        todo, live = [next(iter(g))], set()
        while todo:
            i = todo.pop()
            if i not in live:
                live.add(i)
                todo.extend(g[i]-live)
        need(len(live) == k == len(g), "tree size or connectivity")
    need(seen == (K19 if n == 19 else K18), "host mismatch")
    return adj


def shape(g):
    live = set(g)
    while len(live) > 2:
        live -= {v for v in live if len(g[v] & live) == 1}

    def rooted(i, parent):
        return tuple(sorted(rooted(j, i) for j in g[i] if j != parent))

    return min(rooted(i, None) for i in live)


def profile(g):
    core = {v for v in g if len(g[v]) > 1}
    need(1 <= len(core) <= 3, "wrong core")
    if len(core) <= 2:
        return tuple(sorted(len(g[v])-1 for v in core))
    center, = (v for v in core if len(g[v] & core) == 2)
    ends = sorted(len(g[v])-1 for v in core if v != center)
    return (*ends, len(g[center])-1)


def readback(trees, request, shapes):
    adj = graphs(trees, 19)
    for k in DONORS:
        need(shape(adj[k]) == shapes[k], "donor changed")
    need(profile(adj[19]) == request, "wrong target")


def relabel(tree, a, b):
    def move(i):
        return a if i == b else b if i == a else i
    return {edge(move(i), move(j)) for i, j in tree}


def starter(mode):
    # A parity host on k ordered labels. Split off the first star, or
    # take the alternating path given by the difference with H_(k-2).
    trees = {}
    for order in (list(range(18, 0, -1)), list(range(1, 18))):
        while len(order) >= 2:
            k = len(order)
            if mode == "stars" or (mode == "mixed" and k % 4 in (0, 1)):
                trees[k] = {edge(order[0], j) for j in order[1:]}
                order = order[1:-1]
            else:
                trees[k] = {edge(order[i], order[j]) for i, j in combinations(range(k), 2)
                            if k-2 <= i+j < k}
                order = order[:-2]
    adj = graphs(trees, 18)
    for k, rows in trees.items():
        need(all((i+j >= 19) == (k % 2 == 0) for i, j in rows), "wrong parity")
    return trees, adj, {k: shape(g) for k, g in adj.items()}


def strict(trees, request):
    partial = [0]
    for x in request:
        partial.append(partial[-1]+x)
    labels = [s+int(2*s > 17) for s in partial]
    f = dict(zip(labels, labels[1:]))
    inverse = {f.get(i, i): i for i in range(19) if f.get(i, i) < 18}
    need(set(inverse) == set(range(1, 18)), "strict image")
    result = {k: ({edge(inverse[i], inverse[j]) for i, j in tree} if k % 2 else tree)
              for k, tree in trees.items()}
    result[19] = K19 - set().union(*result.values())
    return result


def subset(weights):
    choices = {0: ()}
    for item, w in weights.items():
        for total, ids in list(choices.items()):
            choices.setdefault(total+w, ids+(item,))
    return choices


def bundles(adj, m):
    def visit(pairs, left, start=0, used=()):
        if not left:
            yield used
        for j in range(start, len(pairs)):
            k, d = pairs[j]
            if d <= left:
                yield from visit(pairs, left-d, j+1, (*used, k))

    for u in range(1, 19):
        pairs = [(k, len(adj[k][u])) for k in DONORS if u in adj[k]]
        for bundle in visit(pairs, m):
            neighbors = set().union(*(adj[k][u] for k in bundle))
            need(len(neighbors) == m, "bundle overlap")
            for v in sorted(neighbors):
                yield u, v, bundle, neighbors


def middle(trees, adj, request):
    a, b, m = request
    owners = {e: k for k in DONORS for e in trees[k]}
    for u, v, bundle, neighbors in bundles(adj, m):
        ids = {k: k for k in DONORS}
        for s in neighbors-{v}:
            old, new = ids[owners[edge(v, s)]], ids[owners[edge(u, s)]]
            for k in ids:
                if ids[k] == old:
                    ids[k] = new
        simple = set(range(1, 19)) - neighbors - {u}
        votes = {s: ids[owners[edge(v, s)]] for s in simple}
        weights = Counter(votes.values())
        need(sum(weights.values()) == 17-m, "weight total")
        keys = subset(weights).get(a)
        if keys is None:
            continue
        chosen = tuple(k for k in DONORS if ids[k] in keys)
        result = {}
        for k in DONORS:
            tree = relabel(trees[k], u, 0) if k in bundle else trees[k]
            result[k] = relabel(tree, v, 0) if k in chosen else tree
        result[19] = ({edge(0, u)} | {edge(u, s) for s in neighbors}
                      | {edge(v if votes[s] in keys else 0, s) for s in simple})
        return result, (u, v, bundle, chosen)
    raise ValueError("no middle example")


def parity_moves(trees, adj):
    for j, end in ((12, 11), (6, 12)):
        parity = [k for k in DONORS if (k % 2 == 0) == (j == 12)]
        for i in range(7, end+1):
            marked, = (k for k in parity if j in adj[k].get(i, ()))
            weights = {k: len(adj[k][i]) for k in parity if k != marked and i in adj[k]}
            choices = subset(weights)
            for size, use in ((5, True), (6, False)):
                keys = choices.get(size - (len(adj[marked][i]) if use else 0))
                if keys is None:
                    continue
                chosen = (*keys, marked) if use else keys
                result = {}
                for k in DONORS:
                    tree = relabel(trees[k], j, 0) if k in parity else trees[k]
                    result[k] = relabel(tree, i, j) if k in chosen else tree
                result[19] = K19 - set().union(*result.values())
                yield result, (j, i, size, chosen)


def example_checks(show):
    smaller_cores = [(17,), *((a, 17-a) for a in range(1, 9))]
    triples = [(a, 17-m-a, m) for m in range(1, 16) for a in range(1, (17-m)//2+1)]
    direct = smaller_cores + [q for q in triples if q[0] <= q[2]]
    hard = [q for q in triples if q[0] > q[2]]
    need((len(direct), len(hard)) == (54, 19), "shape count")
    covered = {(m, a) for m, a, _ in BAD} | {(1, a) for a in range(2, 9)}
    need({(m, a) for a, b, m in hard} == covered, "case split")
    stats = Counter()
    for mode in ("stars", "paths", "mixed"):
        trees, adj, shapes = starter(mode)
        for request in direct:
            readback(strict(trees, request), request, shapes)
            stats["strict"] += 1
        for request in hard:
            result, info = middle(trees, adj, request)
            readback(result, request, shapes)
            stats["middle"] += 1
            if show:
                print(mode, request, "u, v, bundle, chosen", info)
        for result, info in parity_moves(trees, adj):
            readback(result, (6, 6, 5), shapes)
            stats[("even" if info[0] == 12 else "odd") + str(info[2])] += 1
            if show:
                print(mode, "parity j, i, size, chosen", info)
    need(all(stats[key] for key in ("even5", "even6", "odd5", "odd6")), "row examples")
    print("Labelled examples", dict(stats))

    def reject(bad, request, error):
        try:
            readback(bad, request, shapes)
        except ValueError as exc:
            if str(exc) == error:
                return
            raise
        raise ValueError("bad example accepted")

    good, info = middle(trees, adj, (7, 7, 3))
    readback(good, (7, 7, 3), shapes)
    reject(good, (6, 8, 3), "wrong target")
    reject({**good, 2: set()}, (7, 7, 3), "edge count")
    reject({**good, 2: {next(iter(good[3]))}}, (7, 7, 3), "duplicate edge")
    other_trees, _, _ = starter("paths")
    reject(strict(other_trees, (17,)), (17,), "donor changed")
    print("PASS including four negative controls")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--show", action="store_true", help="show example trades by donor order")
    args = parser.parse_args()
    check_arithmetic()
    example_checks(args.show)
