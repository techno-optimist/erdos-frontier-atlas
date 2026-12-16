"""Deterministic controls for rooted-adaptive.md. Python 3.9+."""

from itertools import product
from random import Random


def check(ok):
    if not ok:
        raise ArithmeticError("adaptive test failed")


def ordinary(radius):
    return ((1,) * (2*radius+1), (0,) * (2*radius+1))


def compressed(radius, nu, consecutive, entries):
    """Entries are (type, level, relative parity), with type 3 meaning both."""
    check(len(consecutive) == 4*radius+1)
    coords = range(-radius, radius+1)
    rows = []
    for j, size in enumerate(consecutive, -2*radius):
        rows.append((ordinary(radius)[0],
                     tuple(2*int(size + j + 1 <= r) for r in coords)))

    def gap(parity):
        rows.extend([ordinary(radius)] * (2 + ((len(rows) - parity) % 2)))

    for kind, level, parity in entries:
        check(kind in (1, 2, 3) and -radius < level <= radius+1)
        gap(parity)
        e = [int(level > r) for r in coords]
        rows.append((tuple(1 - 2*int(kind & 1 != 0)*u for u in e),
                     tuple(-2*int(kind & 2 != 0)*u for u in e)))
    gap(nu)
    return rows


def add(state, vector):
    return tuple(x+y for x, y in zip(state, vector))


def leq(first, second):
    return all(x <= y for x, y in zip(first, second))


def passes(radius, nu, consecutive, entries):
    """Test the compressed experiment by keeping undominated cost vectors."""
    rows = compressed(radius, nu, consecutive, entries)
    states = [set() for _ in range(len(rows)+1)]
    for i in (0, 1):
        states[i].add((i - 2*radius,) * (2*radius+1))
    for i, row in enumerate(rows):
        for state in states[i]:
            for d, vector in enumerate(row, 1):
                if i + d > len(rows):
                    continue
                dest = states[i+d]
                new = add(state, vector)
                if not any(leq(old, new) for old in dest):
                    dest.difference_update([old for old in dest if leq(new, old)])
                    dest.add(new)
    limit = tuple(2*r - nu for r in range(-radius, radius+1))
    return any(leq(state, limit) for state in states[-1])


def original(profile, threshold, radius):
    """Uncompressed Hall tests, using f(t) directly. No dominance pruning."""
    limits = tuple(range(threshold-radius, threshold+radius+1))
    n = len(profile)
    frontier = [set() for _ in range(n+1)]
    frontier[0].add((0,) * len(limits))
    for i, (one, two) in enumerate(profile):
        for d, costs in enumerate(((one,), (two, i+1)), 1):
            if i+d > n:
                continue
            increments = tuple(len(costs) if sum(costs) <= t
                               else int(min(costs) <= t) for t in limits)
            frontier[i+d].update(tuple(x+y for x, y in zip(state, increments))
                                 for state in frontier[i])
    return any(all(x <= t for x, t in zip(state, limits)) for state in frontier[n])


def synthetic():
    rng = Random(421)
    total = 0
    for r in (1, 2, 3):
        a, b = 16+4*r, 2*r+3  # artificial integer parameters
        t = a+b
        count = hits = 0
        for _ in range(180):
            nu = rng.randrange(-4, 5)
            k = 2*a+b+nu
            consecutive = [rng.randrange(-3*r-1, 3*r+1) for _ in range(4*r+1)]
            profile = [(a, a) for _ in range(k)]
            for j, size in enumerate(consecutive, -2*r):
                profile[b+j] = (a, a+size)
            entries = []
            for region in (range(b+2*r+3, t-r-2, 4), range(t+r+1, k-3, 4)):
                for base in region:
                    if not rng.randrange(2):
                        continue
                    i = base + rng.randrange(2)
                    kind = 1 if i < t-r else rng.randrange(1, 4)
                    level = rng.randrange(1-r, r+2)
                    entries.append((kind, level, (i-b) % 2))
                    profile[i] = (t+level if kind & 1 else a,
                                  t+level if kind & 2 else a)
            ok = original(profile, t, r)
            check(ok == passes(r, nu, consecutive, entries))
            count += 1
            hits += int(ok)
        check(0 < hits < count)
        total += count
        print("radius", r, "profiles", count, "passing", hits)
    print("synthetic profiles", total)


def gap_checks():
    count = 0
    # Enumerate all local tilings for both possible crossing decisions.
    def costs(n):
        if n == 0:
            yield 0
        if n >= 1:
            for c in costs(n-1):
                yield c+1
        if n >= 2:
            yield from costs(n-2)
    for g in range(2, 19):
        for inside, outside in product((0, 1), repeat=2):
            short = 2 + g % 2
            check(min(costs(g-inside-outside)) ==
                  min(costs(short-inside-outside)))
            count += 1
    print("ordinary gaps", count)


if __name__ == "__main__":
    gap_checks()
    synthetic()
