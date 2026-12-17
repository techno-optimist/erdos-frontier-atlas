"""A test for all star/path requests using counts of low neighborhoods."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from small import families, supports, strategy, capacity, need


def partitions(vertices, groups=()):
    """All set partitions. A block is represented by its vertex mask."""
    if not vertices:
        yield groups
        return
    bit = vertices & -vertices
    rest = vertices ^ bit
    yield from partitions(rest, groups+(bit,))
    for i in range(len(groups)):
        yield from partitions(rest, groups[:i]+(groups[i] | bit,)+groups[i+1:])


@lru_cache(None)
def constraints(m):
    """Precompute which types of low vertices join distinct blocks."""
    full = (1 << m)-1
    tests = set()
    for keep in range(1, full+1):
        lost = m-bin(keep).count("1")
        for parts in partitions(keep):
            demand = len(parts)-1-lost
            if demand <= 0:
                continue
            crossing = tuple(int(sum(bool(t & p) for p in parts) >= 2)
                             for t in range(full+1))
            tests.add((demand, crossing))
    return sorted(tests, reverse=True)


def neighborhoods(rows):
    """Center labels are 1,...,m. The bit for i is 2**(i-1)."""
    return tuple(sum(1 << i for i, r in enumerate(rows) if r >> v & 1)
                 for v in range(max(rows).bit_length()))


def partition_test(rows):
    lows = neighborhoods(rows)
    return all(sum(cross[t] for t in lows) >= target
               for target, cross in constraints(len(rows)))


def endpoint_test(rows):
    lows = neighborhoods(rows)
    forced = 0
    for i in range(len(rows)):
        around=0
        shared=0
        for t in lows:
            if t>>i & 1:
                around |= t
                shared += t != (1 << i)
        if bin(around).count("1") <= 2 or shared < 2:
            forced += 1
    return forced <= 2


def single(rows):
    return partition_test(rows) and endpoint_test(rows)


# First path scores on a low vertex using the indicated neighbors.
# Each row gives the minimum required sum, the score of a second-path
# transition, and the first-path score function.
RULES = {
    "D": (5, 1, lambda s: int(len(s) == 2)),
    "C": (4, 1, lambda s: int(len(s) == 2 and s != (1, 2))),
    "A": (7, 1, lambda s: sum(i <= 2 for i in s) + int(len(s) == 2 and 4 in s)),
    "B": (13, 2, lambda s: sum(i <= 3 for i in s) + int(len(s) == 2 and 4 in s)
          + int(len(s) == 2 and s != (2, 3))),
}


@lru_cache(None)
def limit(mask, name):
    _, weight, score = RULES[name]
    neighbors = [v for v in range(1, 5) if mask >> (v-1) & 1]
    best = 0
    for count in (0, 1, 2):
        for used in combinations(neighbors, count):
            left = sum(v > 1 and v not in used for v in neighbors)
            best = max(best, score(used) + weight * int(left >= 2))
    return best


def cuts(rows):
    """Return violated tests, without computing any paths."""
    need(len(rows) == 4, "expected four centers")
    lows = neighborhoods(rows)
    return "".join(name for name, (target, weight, _) in RULES.items()
                   if weight + sum(limit(t, name) for t in lows) < target)


def accepts(rows):
    need(1 <= len(rows) <= 4, "test established for one through four centers")
    return (all(single(rows[:m]) for m in range(2, len(rows)+1))
            and (len(rows) < 4 or not cuts(rows)))


def audit(m):
    hist = Counter()
    for rows in families(m):
        top = 2*m+1
        hist["total"] += 1
        basic = partition_test(rows)
        possible = basic and endpoint_test(rows)
        need(possible == supports(rows, {top}), ("single", rows))
        hist["single"] += possible
        hist["partition"] += basic
        if m == 5:
            continue
        expected = strategy(rows) is not None
        need(accepts(rows) == expected, ("strategy", rows))
        ready = all(single(rows[:n]) for n in range(2, m+1))
        if ready:
            hist["prefixes"] += 1
            if m == 4:
                failed = cuts(rows)
                need(("D" not in failed) == capacity(rows, 2), ("old bound", rows))
                need((not failed) == supports(rows, {9, 7}), ("double", rows))
                if failed:
                    hist[failed] += 1
        hist["all"] += expected
    print(m, hist, flush=True)
    return hist


if __name__ == "__main__":
    for m, total, single_count, strategies in ((1,1,1,1), (2,3,2,2), (3,29,20,15),
                                               (4,1017,790,366), (5,148986,130599,None)):
        h = audit(m)
        need((h["total"],h["single"]) == (total,single_count), "single census")
        if m <= 4:
            need(h["all"] == strategies, "mixtures")
        if m == 4:
            need(h["prefixes"] == 429 and all(h[t] for t in RULES), "joint tests")
        if m == 5:
            need(h["partition"] == 130910, "last endpoint cases")
    example = ("xa", "ybc", "zwde", "zwfgh", "xwvijk", "ywvlmno")
    rows = tuple(sum(1 << (ord(c)-97) for c in s) for s in example)
    need(single(rows) and not supports(rows, {13}), "six-center separator")
    print("PASS six-center separator")
