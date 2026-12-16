#!/usr/bin/env python3
"""Consecutive once-subdivided stars in odd-order hosts. Python 3.9+."""

from collections import Counter
from functools import reduce
from itertools import combinations, product
from operator import and_, or_
from pathlib import Path
import sys


def require(ok, message):
    if not ok:
        raise ValueError(message)


def count(bits):
    return bin(bits).count("1")


def units(bits):
    while bits:
        yield bits & -bits
        bits &= bits - 1


def validate(rows):
    q = len(rows)
    for i, neighbors in enumerate(rows):
        require(neighbors > 0 and not neighbors & ((2 << i) - 1), "not a forward row")
        require(count(neighbors) == 2 * (q - i), "wrong row size")


def pair(rows):
    """Closed criterion for two subdivided stars and an ordinary star suffix."""
    q = len(rows)
    require(q >= 2, "two levels required")
    common = reduce(and_, rows)
    if not common:
        return False
    before_last = reduce(and_, rows[:-1])
    if before_last & (1 << (q - 1)) or count(common) >= 2:
        return True
    if count(before_last) < 2:
        return False
    outside = ~((1 << q) - 1)
    union = 0
    for s, row in enumerate(reversed(rows), 1):
        union |= row & outside
        if s >= 2 and count(union) < s + 2:
            return False
    return True


def prefix_bound(rows):
    common = rows[0]
    for i, row in enumerate(rows):
        common &= row
        if count(common) < len(rows) - i:
            return False
    return True


def depth(rows):
    """Try the actual hubs and leaves, with no numerical screening."""
    q = len(rows)
    if not q:
        return 0
    next_rows = [0] * q

    def assign(i, used):
        if i < 0:
            yield tuple(next_rows[:-1])
        else:
            for leaf in units(rows[i] & ~used):
                next_rows[i] = rows[i] ^ hub ^ leaf
                yield from assign(i - 1, used | leaf)

    best = 0
    for hub in units(reduce(and_, rows)):
        for remaining in assign(q - 1, ((1 << q) - 1) | hub):
            best = max(best, 1 + depth(remaining))
            if best == q:
                return best
    return best


def audit(rows):
    validate(rows)
    d = depth(rows)
    require((d >= 1) == bool(reduce(and_, rows)), "one-round discrepancy")
    require((d >= 2) == pair(rows), "two-round discrepancy")
    require(d < len(rows) or prefix_bound(rows), "prefix discrepancy")
    return d


def small():
    trap = (510, 476, 240, 48)
    require(prefix_bound(trap) and audit(trap) == 1, "missed nine-vertex trap")
    for q, n in ((2, 7), (3, 9), (4, 9)):
        pools = [[sum(1 << x for x in choice)
                  for choice in combinations(range(i + 1, n), 2 * (q - i))]
                 for i in range(q)]
        counts = Counter(audit(rows) for rows in product(*pools))
        print(f"centers {q}, labels {n}, depth counts", sorted(counts.items()))


def read(path, width, q):
    """Read adjacency masks and independently recover the forced center order."""
    for line in Path(path).read_text().splitlines():
        a = tuple(map(int, line.split()))
        require(len(a) == width and all(0 <= m < 1 << width for m in a), "bad masks")
        require(all(not (m & (1 << i)) for i, m in enumerate(a)), "loop")
        require(all((a[j] >> i) & 1 for i, m in enumerate(a)
                    for j in range(width) if m & (1 << j)), "asymmetry")
        left = (1 << width) - 1
        centers = []
        for d in range(2*q, 0, -2):
            top = [i for i in range(width) if left & (1 << i) and count(a[i] & left) >= d]
            require(len(top) == 1, "cannot peel center")
            centers.append(top[0])
            left ^= 1 << top[0]
        require(not any(a[i] & left for i in range(width) if left & (1 << i)), "outside edge")
        exterior = [i for i in range(width) if left & (1 << i)]
        order = centers + sorted(exterior, key=lambda i: not a[i])
        rows = tuple(sum(1 << j for j, y in enumerate(order)
                         if j > i and a[x] & (1 << y)) for i, x in enumerate(centers))
        validate(rows)
        yield rows


def key(rows, width):
    q = len(rows)
    center = tuple(m & ((1 << q) - 1) for m in rows)
    columns = sorted(sum(((m >> v) & 1) << i for i, m in enumerate(rows))
                     for v in range(q, width))
    return center + tuple(columns)


def extensions(children):
    q = len(children[0]) + 1
    depths = Counter()
    for h in children:
        # The reader put every isolated exterior label at the end.
        if reduce(or_, h).bit_length() <= 2*q:
            rows = ((1 << (2*q + 1)) - 2,) + tuple(m << 1 for m in h)
            depths[audit(rows)] += 1
    print("Minimum width", 2*q + 1, "depth counts", sorted(depths.items()))
    return depths


def census(lower, path, accepted):
    entries = {}
    children = list(read(path, 12, 4))
    require(len({key(h, 12) for h in children}) == len(children) == 572, "bad lower bank")
    seven = list(read(lower, 12, 3))
    require(len({key(h, 12) for h in seven}) == len(seven) == 22, "bad order-seven bank")
    require(extensions(seven) == {1: 2, 4: 12}, "nine-vertex depth counts")
    require(extensions(children) == {1: 38, 2: 3, 5: 90}, "eleven-vertex depth counts")
    for h in children:
        for leaves in combinations(range(1, 13), 10):
            rows = (sum(1 << i for i in leaves),) + tuple(m << 1 for m in h)
            entries[key(rows, 13)] = rows
    require(len(entries) == 27882, "candidate count")
    counts = Counter()
    depths = Counter()
    complete = set()
    for label, rows in entries.items():
        d = audit(rows)
        n = 5 + count(reduce(or_, rows) >> 5)
        depths[n, d] += 1
        counts[n] += 1
        counts[n, 1] += d >= 1
        counts[n, "prefix"] += prefix_bound(rows)
        counts[n, 2] += d >= 2
        counts[n, "both"] += d >= 2 and prefix_bound(rows)
        if d == 5:
            complete.add(label)
    print("width, candidates, one, prefix bound, pair, both, depths 0 through 5")
    for n in (11, 12, 13):
        print(n, counts[n], counts[n, 1], counts[n, "prefix"], counts[n, 2],
              counts[n, "both"], *(depths[n, d] for d in range(6)))
    if accepted:
        chosen = set()
        eleven = list(read(accepted, 13, 5))
        for rows in eleven:
            label = key(rows, 13)
            require(label in complete and label not in chosen, "inconsistent accepted host")
            chosen.add(label)
        print("Individually checked accepted hosts", len(chosen))
        if eleven:
            extensions(eleven)


if __name__ == "__main__":
    if len(sys.argv) not in (1, 3, 4):
        sys.exit("usage: python3 hubs.py [univ7.txt univ9.txt [univ11.txt]]")
    small()
    if len(sys.argv) > 1:
        census(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) == 4 else None)
