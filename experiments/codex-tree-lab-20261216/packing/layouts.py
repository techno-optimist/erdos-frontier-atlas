"""Controls for layouts.md. Python 3.9+ with the adjacent walecki.py."""

from itertools import combinations
from math import factorial, lcm, prod
from pathlib import Path
from random import Random
from runpy import run_path


def check(ok):
    if not ok:
        raise ArithmeticError("layout calculation failed")


def root_ceiling(j, scale=10**10):
    """Round scale * (j!)**(1/j) up, without floating point."""
    x = factorial(j) * scale ** j
    low, high = 0, j * scale
    while high - low > 1:
        mid = (high + low) // 2
        if mid ** j < x:
            low = mid
        else:
            high = mid
    check(low ** j < x <= high ** j)
    return high


def minimum(n, scale=10**10):
    """A certified necessary number of layouts for all path profiles."""
    roots = factorial(n // 2) * factorial(n - n // 2)
    degrees = [n, *range(2, n + 1)]
    upper = prod(root_ceiling(j, scale) for j in degrees)
    return (roots * scale ** n + upper - 1) // upper


def assignments(choices):
    """Permanent by independent subset DP. Each row is a set of labels."""
    counts = {0: 1}
    for row in choices:
        updated = {}
        for mask, c in counts.items():
            for v in row:
                bit = 1 << v
                if not mask & bit:
                    updated[mask | bit] = updated.get(mask | bit, 0) + c
        counts = updated
    return counts.get((1 << len(choices)) - 1, 0)


def profiles(orbits):
    """Explicit injective choices, including the orbit rather than its label."""
    seen = set()

    def branch(row, used, current):
        if row == len(orbits):
            seen.add(current)
            return 1
        total = 0
        for v, orbit in orbits[row].items():
            bit = 1 << v
            if not used & bit:
                total += branch(row + 1, used | bit, current + (orbit,))
        return total

    return branch(0, 0, ()), len(seen)


def check_cuts(n, edges, degrees, denominator):
    unit = [denominator // (i - 1) for i in range(2, n + 1)]
    pair = [[(1 << v) | (1 << w) for v, w in row] for row in edges]
    vertices = [[(1 << v, d) for v, d in row.items()] for row in degrees]
    for mask in range(1 << n):
        k = bin(mask).count("1")
        internal = sum(f * sum(mask & e == e for e in row)
                       for f, row in zip(unit, pair))
        check(internal <= max(k - 1, 0) * denominator)
        # Largest left-side violation over all row sets I, before subtracting k.
        deficit = k * (denominator // n)
        for f, row in zip(unit, vertices):
            outside = sum(d for bit, d in row if not mask & bit)
            deficit += max(denominator - f * outside, 0)
        check(deficit <= k * denominator)
    return 1 << n


def inspect(n, layout, stars=False):
    edges, degrees, orbits = [], [], []
    pool = set(combinations(range(n), 2))
    for i in range(2, n + 1):
        path = layout[i]
        check(len(set(path)) == len(path) == i)
        if stars:
            row = [(v, path[-1]) for v in path[:-1]]
            orbit = {v: int(i > 2 and v == path[-1]) for v in path}
        else:
            row = list(zip(path, path[1:]))
            orbit = {v: min(j, i - 1 - j) for j, v in enumerate(path)}
        degree = dict.fromkeys(path, 0)
        for v, w in row:
            pool.remove(tuple(sorted((v, w))))
            degree[v] += 1
            degree[w] += 1
        edges.append(row)
        degrees.append(degree)
        orbits.append(orbit)
    check(not pool)
    den = lcm(*range(1, n + 1))
    cuts = check_cuts(n, edges, degrees, den)
    maxima = prod(max(row.values()) for row in degrees)
    weight = prod(max(sum(row[v] for v in row if orbit[v] == a)
                      for a in set(orbit.values()))
                  for row, orbit in zip(degrees, orbits))
    if not stars and n >= 3:
        check(weight == 4 ** (n - 2))
    # Reveal singleton last, so every injective choice has a unique completion.
    choices = [*degrees, range(n)]
    count = assignments(choices)
    check(count * n ** n * maxima >= factorial(n) ** 2)
    if n <= 10:
        # Both sides of Bregman's inequality to a common integer power.
        check(count ** den <= prod(factorial(len(r)) ** (den // len(r))
                                   for r in choices))
        direct, distinct = profiles(orbits)
        check(count == direct and distinct <= count)
        check(distinct * n ** n * weight >= factorial(n) ** 2)
        return cuts, count, distinct
    return cuts, count, 0


def layouts(n, methods, rng):
    yield {i: list(range(i)) for i in range(2, n + 1)}, True
    yield methods["doubling"](n, 1, 0), False
    if n % 2 == 0:
        cuts = list(range(n // 2))
        rng.shuffle(cuts)
        paths = {}
        for i, cut in enumerate(cuts):
            path = methods["hamilton"](n, i)
            if rng.getrandbits(1):
                path.reverse()
            if cut:
                paths[cut + 1] = path[:cut + 1]
            paths[n - cut] = path[cut:]
        yield paths, False


def main():
    methods = run_path(str(Path(__file__).with_name("walecki.py")))
    rng = Random(20261216)
    samples = cuts = assignments_total = profiles_total = 0
    for n in range(1, 15):
        for layout, stars in layouts(n, methods, rng):
            c, w, h = inspect(n, layout, stars)
            samples += 1
            cuts += c
            assignments_total += w
            profiles_total += h
    print("layouts", samples, "column subsets", cuts)
    print("assignment sum through 14", assignments_total)
    print("profile sum through 10", profiles_total)
    for n in (21, 51, 101, 201, 501):
        print(n, "requires at least", minimum(n), "layouts")


if __name__ == "__main__":
    main()
