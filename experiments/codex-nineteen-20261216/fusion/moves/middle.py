"""Finite checks of the middle-pair constructions. The proof is in middle.md."""
from itertools import permutations


def require(ok):
    if not ok:
        raise ValueError("construction failed")


def half(vertices):
    return {(a, b) if a < b else (b, a)
            for i, a in enumerate(vertices)
            for j, b in enumerate(vertices) if i < j and i + j < len(vertices)}


def rename(edges, mapping):
    return {tuple(sorted((mapping.get(a, a), mapping.get(b, b)))) for a, b in edges}


def check_tree(edges, order):
    require(len(edges) == order - 1)
    seen = {next(iter(edges))[0]}
    while True:
        more = {v for e in edges if seen.intersection(e) for v in e} - seen
        if not more:
            break
        seen |= more
    require(len(seen) == order)


def example(d, mask):
    # Columns are 0 .. d-1, then z and w. Row i has label n-i.
    z, w = d, d + 1
    n = 2 * d + 2
    x = {j for j in range(d) if mask >> j & 1}
    y = set(range(d)) - x
    require(d - 1 in x)
    a = {(z, w)} | {(j, z if j in x else w) for j in range(d)}
    a |= {(i - 1, n - i) for i in range(1, d + 1)}
    b = {(j, w if j in x else z) for j in range(d)}
    if y:
        t = min(y)
        b.add((t, d - 1))
        b |= {(min(t, i - 2), n - i) for i in range(2, d)}
        # The low rows are in descending order of their sizes.
        order = [j for j in range(d - 1) if j != t] + [t, n - d]
        if d > 2:
            order.append(d - 1)
        order.extend(n - i for i in range(d - 1, 2, -1))
    else:
        b |= {(i - 2, n - i) for i in range(2, d + 1)}
        order = list(range(d)) + [n - i for i in range(d, 2, -1)]
    require(len(order) == len(set(order)) == n - 4)
    require(not (a & b) and not ((a | b) & half(order)))
    require(a | b | half(order) == half(list(range(n))))
    check_tree(a, n)
    check_tree(b, n - 2)
    return a, b, half(order)


def recover(edges, d):
    """Read the partition from the internal edge. None means ordinary."""
    n = 2 * d + 2
    deg = [0] * (n + 2)
    for i, j in edges:
        require(i < j)
        deg[i] += 1
        deg[j] += 1
    require({v for v, k in enumerate(deg) if k > d + 1} == set(range(d)))
    require(deg[:d] == list(range(n - 1, n - 1 - d, -1)))
    [(s, t)] = [(i, j) for i, j in edges if i >= d]
    full = (1 << d) - 1
    ends = [sum(1 << j for j in range(d) if (j, v) in edges) for v in (s, t)]
    if ends == [full, full]:
        return None
    p = min(ends)
    require(full in ends or (ends[0] ^ ends[1]) == full)
    return max(p, full ^ p)


def check(k):
    n, d = 2 * k, k - 1
    z, w = d, d + 1
    h = half(list(range(n)))
    top = 1 << (d - 1)
    targets = set()
    count = 0
    for part in range(top, 2 * top):
        # Normalize the upper-bound move by choosing the side containing 0.
        moved = part if part & 1 else part ^ (2 * top - 1)
        target = set(h)
        for j in range(d):
            if moved >> j & 1:
                target.remove((j, z))
                target.add((j, n))
        require(recover(target, d) == part)
        targets.add(part)

        a, b, rest = example(d, part)
        found = False
        # Normalize A, leaving only B free. Two spare slots suffice for all types.
        for r, s in permutations((z, w, n, n + 1), 2):
            other = rename(b, {z: r, w: s})
            if other & (a | rest):
                continue
            changed = a | other | rest
            got = recover(changed, d)
            if got is None:
                require(changed == h)
            else:
                require(got == part)
                found = True
                count += 1
        require(found)
    require(len(targets) == top)
    return len(targets), count


if __name__ == "__main__":
    for size in range(3, 13):
        parts, moves = check(size)
        print(f"Order {2 * size}: {parts} bipartitions, {moves} changed injections")
