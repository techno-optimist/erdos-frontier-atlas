"""Short list lemma and two-branch examples. Run with Python 3.9+."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

DONORS = (*range(2, 17), 18, 19)
ALL = set(range(19))


def require(test, message):
    if not test:
        raise ValueError(message)


def subset(weights):
    """One witness per sum. A key with zero weight can safely stay off."""
    table = {0: ()}
    for key, weight in weights.items():
        for total, ids in list(table.items()):
            table.setdefault(total + weight, ids + (key,))
    return table


def partitions(left, low=1):
    if not left:
        yield ()
    for first in range(low, left + 1):
        for tail in partitions(left - first, first):
            yield (first, *tail)


def short_lists():
    cases = 0
    failures = []
    for size in range(5, 14):
        for seq in partitions(size):
            if len(seq) < 5:
                continue
            cases += 1
            if not {2, 4}.issubset(subset(dict(enumerate(seq)))):
                failures.append(seq)
    require(set(failures) == {(1, 3, 3, 3, 3), (1, 1, 1, 5, 5)}, "exceptions")
    print(cases, "short lists, exactly two exceptions")

    # Fallback at seven positive groups. Try all choices of which weight
    # pays, which group joins it (including an empty one), and which
    # remaining positive group is forbidden. This includes extra cases.
    trials = 0
    for seq in partitions(15):
        if len(seq) != 7 or seq.count(2) < 3:
            continue
        for payer in range(7):
            for partner in range(8):
                amounts = [*seq, 0]
                amounts[payer] -= 1
                if payer != partner:
                    amounts[payer] += amounts[partner]
                    amounts[partner] = 0
                for off in range(8):
                    if amounts[off]:
                        options = {i: a for i, a in enumerate(amounts) if i != off and a}
                        require({2, 4}.issubset(subset(options)), "fallback failed")
                        trials += 1
    require(trials, "no fallback cases")
    print(trials, "fallback operations")


def pair(i, j):
    return (i, j) if i < j else (j, i)


def inspect(trees):
    """Recover the owners and adjacency without using the reported moves."""
    owners, graphs = {}, {}
    for k in range(2, 20):
        require(len(trees[k]) == k-1, "edge count")
        g = graphs[k] = {}
        for i, j in trees[k]:
            edge = pair(i, j)
            require(0 <= edge[0] < edge[1] < 19, "invalid edge")
            require(edge not in owners, "repeated edge")
            owners[edge] = k
            g.setdefault(i, set()).add(j)
            g.setdefault(j, set()).add(i)
        seen, todo = set(), [next(iter(g))]
        while todo:
            i = todo.pop()
            if i not in seen:
                seen.add(i)
                todo.extend(g[i] - seen)
        require(len(seen) == len(g) == k, "tree size or connectivity")
    require(len(owners) == 171, "incomplete graph")
    return owners, graphs


def shape(g):
    """A canonical nested tuple, rooted at a center of the tree."""
    live = set(g)
    while len(live) > 2:
        live -= {i for i in live if len(g[i] & live) == 1}

    def visit(i, parent):
        return tuple(sorted(visit(j, i) for j in g[i] if j != parent))

    return min(visit(i, None) for i in live)


def check_result(result, shapes, x, v, u, a, b):
    _, graphs = inspect(result)
    for k in DONORS:
        require(shape(graphs[k]) == shapes[k], "donor changed")
    target = graphs[17]
    internal = {i: len(row) for i, row in target.items() if len(row) > 1}
    require(internal == {x: 16-a-b, v: a+1, u: b+1}, "wrong branches")
    require({v, u} <= target[x], "wrong branch attachment")


def starter(t, x, w):
    def move(i, k):
        return 0 if k % 2 and i == 1 and x == 1 else i
    trees = {k: [(move(i, k), move(j, k)) for i, j in t[str(k)]]
             for k in range(2, 19)}
    trees[19] = trees[17] + [(x, w), (0, 18)]
    trees[17] = [(x, i) for i in sorted(ALL - {x, w, 18})]
    return trees


def bundles(graphs, available):
    for u in sorted(available):
        leaves = []
        for k in range(2, 17):
            at = graphs[k].get(u, set())
            if not at <= available:
                continue
            if len(at) == 1:
                record = (k, next(iter(at)))
                leaves.append(record)
                yield "single", u, [record]
            if len(at) == 2:
                yield "joint", u, [(k, s) for s in sorted(at)]
        for both in combinations(leaves, 2):
            yield "separate", u, both


def classes(x, v, A, owners, loan=None):
    # Equivalence relation on all donors, including those with no votes.
    groups = {k: k for k in DONORS}

    def join(i, j):
        old, new = groups[i], groups[j]
        for k in groups:
            if groups[k] == old:
                groups[k] = new

    for z in ALL - A - {x}:
        join(owners[pair(x, z)], owners[pair(v, z)])
    counted = A - {v}
    if loan:
        u, records = loan
        for k, s in records:
            join(k, owners[pair(v, s)])
            counted.remove(s)
    weights = Counter(groups[owners[pair(v, s)]] for s in counted)
    if loan:
        del weights[groups[owners[pair(v, u)]]]
    return groups, weights


def switch(trees, x, v, A, u, records, chosen):
    suppliers = {k for k, s in records}
    require(len(records) == len({s for k, s in records}), "repeated endpoint")

    def image(i, k):
        if i == u and k in suppliers:
            return v if k in chosen else x
        if k in chosen:
            return v if i == x else x if i == v else i
        return i

    result = {k: [(image(i, k), image(j, k)) for i, j in trees[k]]
              for k in DONORS}
    # Rebuild the new tree directly from the edges changing ownership.
    new = {pair(x, i) for i in A}
    for k in chosen:
        for i, j in trees[k]:
            if v in (i, j):
                s = i if j == v else j
                if s in A:
                    new.remove(pair(x, s))
                    new.add(pair(v, s))
    for k, s in records:
        new.remove(pair(v if k in chosen else x, s))
        new.add(pair(u, s))
    result[17] = sorted(new)
    return result


def reject(test, why):
    try:
        test()
    except ValueError as exc:
        if str(exc) == why:
            return
        raise
    raise ValueError("undetected error: " + why)


def demonstrate(trees, x, w, stats):
    owners, graphs = inspect(trees)
    shapes = {k: shape(graphs[k]) for k in DONORS}
    A = graphs[17][x]
    require(A == ALL - {x, w, 18}, "wrong star")
    require(all(x not in graphs[k] for k in range(2, 17)), "center in donor")
    got = set()
    for v in sorted(A):
        _, original = classes(x, v, A, owners)
        if len(original) < 8:
            continue
        stats["centers"] += 1
        tested = set()
        for tag, u, records in bundles(graphs, A - {v}):
            if tag in tested:
                continue
            b = len(records)
            groups, weights = classes(x, v, A, owners, (u, records))
            require(len(weights) >= len(original)-b-1 and sum(weights.values()) <= 14-b,
                    "lost too many groups or kept too much weight")
            ways = subset(weights)
            for a in (2, 4):
                require(a in ways, "subset missing")
                chosen = {k for k in DONORS if groups[k] in ways[a]}
                result = switch(trees, x, v, A, u, records, chosen)
                check_result(result, shapes, x, v, u, a, b)
                if not stats["controls"]:
                    reject(lambda: check_result(result, shapes, x, v, u, a+1, b),
                           "wrong branches")
                    reject(lambda: inspect({**result, 17: result[17][1:]}), "edge count")
                    bad = [result[17][0], *result[17][:-1]]
                    reject(lambda: inspect({**result, 17: bad}), "repeated edge")
                    reject(lambda: switch(trees, x, v, A, u, records * 2, chosen),
                           "repeated endpoint")
                    wrong = {**shapes, 3: shapes[2]}
                    reject(lambda: check_result(result, wrong, x, v, u, a, b), "donor changed")
                    stats["controls"] = 5
                stats[tag] += 1
                got.add((a, b))
            tested.add(tag)
        require(tested & {"joint", "separate"}, "no pair")
    require(len(got) == 4, "missing target in example")
    stats["starts"] += 1


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--page", type=Path,
                        default=Path(__file__).resolve().parents[1] / "double.html")
    args = parser.parse_args()
    short_lists()
    line, = (s for s in args.page.read_text(encoding="utf8").splitlines()
             if s.startswith("const STARTERS="))
    sources = json.loads(line[len("const STARTERS="):].rstrip(";"))
    stats = Counter()
    for name in ("paths", "stars", "mixed"):
        for x in (0, 1):
            for w in sorted(set(range(18)) - {x}):
                demonstrate(starter(sources[name], x, w), x, w, stats)
    require(stats["starts"] == 102 and all(stats[s] for s in ("joint", "separate")),
            "insufficient examples")
    print("PASS", dict(stats))


if __name__ == "__main__":
    main()
