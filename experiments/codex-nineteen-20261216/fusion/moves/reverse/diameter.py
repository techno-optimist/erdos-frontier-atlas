"""Choose the parameters for every tree of diameter four through order 20."""
from collections import Counter
from pathlib import Path
import runpy


test = runpy.run_path(str(Path(__file__).with_name("several.py")))
partitions, require, peel, shape, trials, construction = (
    test[name] for name in ("partitions", "require", "peel", "shape", "trials", "construction"))


def assignment(n, sizes):
    e = sizes.count(1)
    b, *rest = [z-1 for z in sizes if z > 1]
    r = len(sizes) - 1
    if sum(rest) <= r:
        first, _ = peel(n+1, tuple(rest) + (b, r))
        cut = sum(rest) + b
        shape(first, n+1, cut + (2*cut > n-1), r+1, [b] + rest)
        return None

    fixed, later = [], []
    slack = e
    for z in sorted(rest):
        if z == 1:
            fixed.append(z)
        elif not later and z-1 <= slack:
            slack -= z-1
            fixed.append(z)
        else:
            later.append(z)
    require(later and 0 <= slack <= b-2, "did not stop at overflow")
    later.reverse()
    ones = len(later)-1
    if len(later) >= 2 and sum(fixed)+later[-1] <= r-1:
        u = later.pop()
        fixed.append(u)
        ones = max(0, len(later)-u)
    m = len(later)
    other = tuple(fixed) + (1,)*ones
    gains = tuple(x-(1 <= j <= ones) for j, x in enumerate(later))
    require(sum(other) <= r-1 and 1 <= m <= r and 3*(m+1)+e <= n, "branch count")
    require(n-2*r-sum(gains) >= b-slack >= 2, "not enough slack")

    # Recreate the complete branch-size partition, counting direct leaves.
    slots = [0]*r
    for i, load in enumerate(other):
        slots[sum(other[i:])] = load
    for i, load in enumerate(gains):
        slots[i] += load
    actual = sorted((x+1 for x in slots + [b]), reverse=True)
    require(tuple(actual) == sizes and 1+r+b+sum(other)+sum(gains) == n, "wrong spanning shape")
    return r, gains, other


def replay(n):
    counts = Counter()
    checked = 0
    widest = []
    for sizes in partitions(n):
        if len(sizes) < 2 or sizes[1] == 1:
            continue
        data = assignment(n, sizes)
        if data is None:
            counts[0] += 1
            continue
        r, gains, other = data
        tests = trials(n, r, gains)
        factors = next(tests)
        require(min(factors) >= 1, "empty family")
        require(len(gains) <= (n//3-2 if n >= 12 else 2), "too many donors")
        if len(gains) == 4:
            widest.append((sizes, factors))
        if n == 18 and sizes in ((4, 4, 4, 3, 3), (4, 4, 4, 4, 2)):
            require(data[:2] == (4, (3, 2, 2)) and factors == [3, 9, 2], "three-donor case")
        for choice in tests:
            construction(n, r, gains, other, choice)
            checked += 1
        counts[len(gains)] += 1
    total = sum(counts.values())
    require(total == len(partitions(n))-n, "missing tree")
    print(n+1, total, *(counts[k] for k in range(5)), checked)
    if n == 18:
        require(widest == [((3,)*6, [1, 14, 6, 2])], "order-19 case")
    if n == 19:
        require(widest == [((4,)+(3,)*5, [3, 14, 6, 2])], "order-20 case")
    return total, counts


if __name__ == "__main__":
    print("order total strict m1 m2 m3 m4 checks")
    for n in range(4, 20):
        replay(n)
