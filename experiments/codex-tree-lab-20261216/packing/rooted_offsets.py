"""Quadratic offset selection for path-offsets.md. Run python3 -IB rooted_offsets.py."""

from collections import Counter
from itertools import combinations_with_replacement
from random import Random


def check(ok):
    if not ok:
        raise ArithmeticError("invalid distance schedule")


def norm(n, z):
    return min(z % n, (-z) % n)


def vertical(m, t):
    """Formula (2), also valid for any other index J = m-t."""
    return (m + t) // 2 if (m + t) % 2 == 0 else (m - t - 1) // 2


def high(m, k, c):
    """Formula (3) when J > k."""
    return ((-c if k % 2 else c) + k // 2) % m


def low(k, t):
    """Formula (4) when t < k."""
    check(0 <= t < k)
    return (k + t) // 2 if (k + t) % 2 == 0 else (k - t - 1) // 2


def choices(m, t, c, i, k):
    """One or two regular options for a row other than the adjustable one."""
    j = m - t[i]
    check(j >= k)
    if j == k:
        return k, k
    x = high(m, k, c[i])
    if t[i] == k:
        return 0, 1 if k > 1 else x
    if t[i] < k:
        return x, low(k, t[i])
    return x, x


def add_choices(t, c, k, special, pivot):
    """One row has a whole interval of options. The others have at most two."""
    m = len(t)
    base = [0] * m
    optional = []
    for i in range(m):
        if i == pivot:
            continue
        if i == special:
            x, y = t[i], (t[i] + k) % m
        else:
            x, y = choices(m, t, c, i, k)
        base[i] = x
        if x != y:
            optional.append((i, (y - x) % m))

    # The pivot contributes an absolute offset, other rows an optional change.
    check(m - t[pivot] == k or t[pivot] == k)
    interval = range(k, m) if m - t[pivot] == k else range(k)
    reached = list(interval)
    previous = [None] * m
    for v in reached:
        previous[v] = (-1, pivot)
    target = -sum(base) % m
    for i, shift in optional:
        if previous[target] is not None:
            break
        # Only process residues present before this option was added.
        for j in range(len(reached)):
            v = reached[j]
            w = (v + shift) % m
            if previous[w] is None:
                previous[w] = (v, i)
                reached.append(w)

    check(previous[target] is not None)
    while target != -1:
        source, i = previous[target]
        if i == pivot:
            base[i] = target
        else:
            base[i] = (base[i] + target - source) % m
        target = source
    return base


def scan(t, c, pivot, specials, allow_interval):
    """Even m. For each special and step, all high except possibly the minimum."""
    m = len(t)
    S = sum(c)
    a = t[pivot]
    for e in specials:
        if e == pivot:
            continue
        for k in range(m // 2):
            # Total for all regular rows taken high, excluding the pivot.
            rest = S - c[e] - c[pivot]
            subtotal = ((-rest if k % 2 else rest) + (m - 2) * (k // 2)) % m
            for spoke in (t[e], (t[e] + k) % m):
                need = (-subtotal - spoke) % m
                if (need == high(m, k, c[pivot])
                        or (a < k and need == low(k, a))
                        or (allow_interval and 0 < a == k and need < k)):
                    offsets = [high(m, k, v) for v in c]
                    offsets[pivot], offsets[e] = need, spoke
                    return k, e, offsets
    return None


def select(t):
    """Return step, special index or None, offsets, and proof case."""
    m = len(t)
    c = [vertical(m, v) for v in t]
    if sum(c) % m == 0:
        return 0, None, c, "vertical"
    a, b = min(t), max(t)
    first, last = t.index(a), t.index(b)
    check(first != last)
    k = m - b
    if 2 * k < m:
        return k, first, add_choices(t, c, k, first, last), "small even"
    if not m % 2 and 2 * b == m:
        result = scan(t, c, first, [last], True)
        check(result is not None)
        return (*result, "distance m")
    if m % 2 or 4 * b >= m:
        e = next(i for i in range(m) if i not in (first, last))
        case = "odd classes" if m % 2 else "wide interval"
        return b, e, add_choices(t, c, b, e, last), case

    result = scan(t, c, first, range(m), False)
    if result is not None:
        return (*result, "narrow scan")
    check(all(v == b for i, v in enumerate(t) if i != first))
    return b, first, add_choices(t, c, b, first, last), "narrow repetition"


def build(distances):
    """Each t=m-J is the relative spoke class, even outside Sections 4-6."""
    m = len(distances)
    n = 2 * m + 1
    check(m >= 1 and all(isinstance(d, int) and 1 <= d <= m for d in distances))
    t = [(d - 1) // 2 if d % 2 else m - d // 2 for d in distances]
    k, special, offsets, case = select(t)
    rows = []
    for i, (x, d) in enumerate(zip(offsets, distances)):
        if i == special:
            pair = (0, 2 * t[i] + 1)
        else:
            u, v = 2 * x + 1, 2 * ((x - k) % m) + 1
            pair = (u, v if norm(n, u - v) == d else n - v)
        rows.append((x, pair))
    verify(distances, k, rows)
    return k, rows, case


def schedule(distances):
    """As in path_offsets.py, return (step, [(offset, (position, position)), ...])."""
    k, rows, _ = build(distances)
    return k, rows


def verify(distances, k, rows):
    """Check the positions themselves independently of the formula for t."""
    m = len(distances)
    n = 2 * m + 1
    check(len(rows) == m and 0 <= 2 * k < m)
    check(sum(x for x, _ in rows) % m == 0)
    spokes = 0
    for d, (x, pair) in zip(distances, rows):
        u, v = pair
        check(0 <= x < m and 0 <= u < n and 0 <= v < n)
        check(min(abs(u - v), n - abs(u - v)) == d)
        classes = []
        for p in pair:
            if p:
                j = min(p, n - p)
                classes.append(((j // 2) if j % 2 else -(j // 2)) % m)
        expected = [x, (x - k) % m]
        if len(classes) == 1:
            spokes += 1
            check(classes[0] in expected)
        else:
            check(sorted(classes) == sorted(expected))
    check(spokes == 1 if k else spokes <= 1)


def main():
    cases = Counter()
    for m in range(1, 11):
        for ds in combinations_with_replacement(range(1, m + 1), m):
            k, rows, case = build(ds)
            cases[case] += 1
    print("all multisets through n=21", sum(cases.values()), dict(cases))

    rng = Random(20261216)
    cases.clear()
    for m in list(range(11, 101)) + [127, 128, 251, 256, 511, 512]:
        for ds in (
            [rng.randint(1, m) for _ in range(m)],
            [2 * rng.randrange((m + 1) // 2) + 1 for _ in range(m)],
            [2 * rng.randrange(max(2, (m + 3) // 4)) + 1 for _ in range(m)],
            [1] + [3] * (m - 1),
            [3] + [1] * (m - 1),
            [m] + [m - 1] * (m - 1),
            [m, 1] + [m - 2] * (m - 2),
        ):
            rng.shuffle(ds)
            k, rows, case = build(ds)
            cases[case] += 1
    print("additional cases", sum(cases.values()), dict(cases))

    # Force every choice in the narrow scan to fail, then use the fallback.
    hard = 0
    for b in list(range(2, 16)) + [30, 31, 62, 63, 126, 127]:
        m, a = (8 * b, 1) if b % 2 else (8 * b + 2, 0)
        ds = [2 * a + 1] + [2 * b + 1] * (m - 1)
        rng.shuffle(ds)
        k, rows, case = build(ds)
        check(case == "narrow repetition" and k == b)
        hard += 1
    print("forced fallback cases", hard)


if __name__ == "__main__":
    main()
