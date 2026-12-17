"""Short arithmetic checks and explicit examples of both lifts."""
from collections import defaultdict
from itertools import combinations


def require(ok):
    if not ok:
        raise ValueError("failed lift")


def parts(n, minimum=1):
    if not n:
        yield ()
    for j in range(minimum, n + 1):
        for row in parts(n - j, j):
            yield (j,) + row


def sums(row):
    mask = 1
    for x in row:
        mask |= mask << x
    return {j for j in range(mask.bit_length()) if mask >> j & 1}


def arithmetic():
    bad = [r for r in parts(13) if len(r) >= 5 and 3 not in sums(r)]
    require(bad == [(2, 2, 2, 2, 5)])
    for r in parts(15):
        if len(r) >= 7:
            for j in range(len(r)):
                require(2 in sums(r[:j] + r[j + 1:]))
        if len(r) == 7 and r.count(1) <= 1:
            require(r.count(2) >= 4)
    for a in range(1, 18):
        # A decrement alone or the join of two positive groups.
        for b in range(18 - a):
            d = a + b - 1
            length_loss = 1 + (b > 0) - (d > 0)
            one_loss = (a == 1) + (b == 1) - (d == 1)
            require(length_loss <= 1 and one_loss <= 1)
            if one_loss == length_loss == 1:
                values = [x for x in (a, b) if x]
                values.remove(1)
                require(values == ([d] if d else []))
    for h in range(2, 19):
        require((46*h - 3*h*h - 176 >= 0) == (h == 8))
        require(50*h - 3*h*h - 210 < 0)


def edge(a, b):
    require(a != b)
    return min(a, b), max(a, b)


def complete(n):
    return set(combinations(range(n), 2))


def fixture(n, paths):
    """One tree per order, either nested stars or nested parity paths."""
    base = {}
    for k in range(2, n + 1):
        if not paths:
            base[k] = {edge(k - 1, i) for i in range(k - 1)}
            continue
        if (n - k) % 2:
            labels = [n - 1 - j for j in range(k)]
        else:
            labels = list(range(k))
        base[k] = {edge(labels[i], labels[j]) for i, j in combinations(range(k), 2)
                   if i + j in (k - 2, k - 1)}
    for k, edges in base.items():
        seen = {next(iter(edges))[0]}
        for _ in range(k):
            old = len(seen)
            for a, b in edges:
                if a in seen or b in seen:
                    seen.update((a, b))
            if len(seen) == old:
                break
        require(len(seen) == k and len(edges) == k - 1)
    require(set.union(*base.values()) == complete(n))
    return base


def swap(base, chosen, a, b):
    perm = {a: b, b: a}
    return {k: ({edge(perm.get(i, i), perm.get(j, j)) for i, j in es}
                if k in chosen else es) for k, es in base.items()}


def colours(base):
    result = {e: k for k, edges in base.items() for e in edges}
    require(len(result) == sum(len(es) for es in base.values()))
    return result


def candidates(base, p, r):
    """Choose r neighbours in pairs of whole occurrences at y."""
    n = max(base)
    c = colours(base)
    by_label = [defaultdict(set) for _ in range(n)]
    for (i, j), k in c.items():
        by_label[i][k].add(j)
        by_label[j][k].add(i)
    high = {i for i in range(n) if len(by_label[i]) >= p}
    for y in sorted(high):
        at = by_label[y]
        ones = [k for k, adj in at.items() if len(adj) == 1 and adj <= high]
        twos = [k for k, adj in at.items() if len(adj) == 2 and adj <= high]
        for t in range(r // 2 + 1):
            for a in combinations(twos, t):
                for b in combinations(ones, r - 2*t):
                    labels = set.union(*(at[k] for k in a + b))
                    require(len(labels) == r)
                    yield y, labels, a + b


def groups(base, y, v, simple, avoid_mark):
    x = max(base)
    c = colours(base)
    marks = []
    group = {k: {k} for k in base}
    for z in set(range(x)) - {y, v} - simple:
        a, b = c[edge(x, z)], c[edge(v, z)]
        marks.append(a)
        merged = group[a] | group[b]
        for k in merged:
            group[k] = merged
    weights = defaultdict(set)
    for s in simple:
        key = frozenset(group[c[edge(v, s)]])
        if not avoid_mark or not key.intersection(marks):
            weights[key].add(s)
    return weights


def selections(weights, a):
    for k in range(1, min(a, len(weights)) + 1):
        for chosen in combinations(weights, k):
            if sum(len(weights[g]) for g in chosen) == a:
                yield set.union(*(set(g) for g in chosen))


def check_result(base, y, want):
    """Every old tree is a relabelling. Check all edges including the new tree."""
    x = max(base)
    old = colours(base)
    host = complete(x + 1)
    require(set(old) <= host)
    rest = host - set(old)
    for hub, count in want.items():
        rest.remove(edge(y, hub))
    counts = dict.fromkeys(want, 0)
    leaves = set()
    for i, j in rest:
        if i not in counts:
            i, j = j, i
        require(i in counts and j not in counts and j != y and j not in leaves)
        leaves.add(j)
        counts[i] += 1
    require(counts == want and len(leaves) == x - len(want))


def nineteen(paths):
    x = 18
    initial = fixture(x, paths)
    total = good = 0
    for y, hubs, selected in candidates(initial, 8, 2):
        total += 1
        base = swap(initial, selected, y, x)
        simple = set(range(x)) - hubs - {y}
        if min(len(groups(base, y, i, simple, False)) for i in hubs) < 7:
            continue
        good += 1
        done = False
        for v, w in (sorted(hubs), sorted(hubs, reverse=True)):
            first = groups(base, y, v, simple, True)
            for chosen in selections(first, 2):
                after = swap(base, chosen, v, x)
                left = simple - set.union(*(s for g, s in first.items() if g <= chosen))
                require(len(left) == 13)
                second = groups(after, y, w, left, False)
                option = next(selections(second, 3), None)
                if option is not None:
                    check_result(swap(after, option, w, x), y, {v: 2, w: 3, x: 10})
                    done = True
                    break
            if done:
                break
        require(done)
    require(good > 0)
    print("Paths" if paths else "Stars", good, "good choices lifted from", total, "candidates")


def general(n, p, r, loads):
    d = sum(loads[:-1])
    require(6*n*(n + 1) - 12 > 12*n*(p - 1) + (2*n + 2*r - 2*p - 1)**2)
    require(3*p >= n + 2 + 2*(r + d) and max(loads) <= p - r - d - 1)
    initial = fixture(n, False)
    y, hubs, selected = next(candidates(initial, p, r))
    base = swap(initial, selected, y, n)
    simple = set(range(n)) - hubs - {y}
    want = dict.fromkeys(hubs, 0)
    for v, load in zip(sorted(hubs), loads):
        want[v] = load
        weights = groups(base, y, v, simple, False)
        options = {0: set()}
        for group, leaves in weights.items():
            for value, chosen in list(options.items()):
                options.setdefault(value + len(leaves), chosen | group)
        chosen = options[load]
        base = swap(base, chosen, v, n)
        simple -= set.union(*(s for g, s in weights.items() if g <= chosen))
    want[n] = n - 1 - r - sum(loads)
    check_result(base, y, want)
    print("Lifted to", n + 1, "with loads", sorted(want.values()))


if __name__ == "__main__":
    arithmetic()
    nineteen(False)
    nineteen(True)
    general(76, 29, 2, [2, 24])
    general(244, 89, 4, [2, 2, 2, 78])
    general(244, 89, 4, [2, 2, 78])
    corrupted = fixture(18, False)
    corrupted[2] = {next(iter(corrupted[3]))}
    try:
        colours(corrupted)
    except ValueError:
        print("Duplicate edge rejected")
    else:
        raise ValueError("accepted overlapping trees")
