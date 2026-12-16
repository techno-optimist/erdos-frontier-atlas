"""Finite controls for tails.md. This is not an all-input algorithm."""

from collections import defaultdict
from itertools import combinations
from math import isqrt
from pathlib import Path
from random import Random
from runpy import run_path


def check(ok):
    if not ok:
        raise ArithmeticError("prime-core or tail check failed")


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def assignment(options):
    """Find distinct representatives by augmenting paths."""
    chosen, occupied = {}, {}
    for first in sorted(options, key=lambda i: len(options[i])):
        queue, source = [first], {}
        found = False
        for row in queue:
            for y in options[row]:
                if y in source:
                    continue
                source[y] = row
                if y not in occupied:
                    found = True
                    break
                queue.append(occupied[y])
            if found:
                break
        check(found)
        while True:
            row = source[y]
            old = chosen.get(row)
            chosen[row], occupied[y] = y, row
            if old is None:
                break
            y = old
    return chosen


def parity_controls():
    patterns = biases = 0
    for r in range(1, 14, 2):
        for first in (False, True):
            for mask in range(1 << r):
                present = first
                valid = True
                for j in range(r):
                    hit = bool(mask & (1 << j))
                    valid &= not (hit and present)
                    present = not (present or hit)
                indices = [j + 1 for j in range(r) if mask & (1 << j)]
                check(valid == all(k % 2 == (s + 1 + int(first)) % 2
                                   for s, k in enumerate(indices)))
                patterns += 1
    for b in range(2, 65):
        reachable = set()
        for length in range(2, b + 1):
            for step in (-1, 1):
                evens = [(j + step) % length if j < length else j for j in range(b)]
                order = [1]
                for j, slot in enumerate(evens):
                    order.extend([2 * slot + 2, 2 * j + 3])
                reachable.add(sum(min(x, y) % 2 for x, y in zip(order, order[1:])))
                biases += 1
        check(reachable == set(range(2, 2 * b - 1)))
    return patterns, biases


def exceptional_order(r, low, rng):
    order = list(range(1, r + 1))
    frozen = set()
    if low and low != r:
        order[low - 1], order[-1] = r, low
        frozen = {low - 2, low, r - 2}
    even_slots = [j for j in range(1, r, 2) if j not in frozen]
    for start in range(0, len(even_slots), 3):
        slots = even_slots[start:start + 3]
        values = [order[j] for j in slots]
        rng.shuffle(values)
        for j, value in zip(slots, values):
            order[j] = value
    check(not low or order[-1] == low)
    check(all(j % 2 == k % 2 for j, k in enumerate(order, 1)))
    return order, frozen


def example(r, p, seed, doubling):
    """Build one layout, selecting roots from the appropriate arcs."""
    check(prime(p) and r % 2 == 1)
    m, e, t = p // 2, 3 * r, r // 2
    rng = Random(seed)
    roots = {}
    paths = {}
    steps = list(range(1, m + 1))
    rng.shuffle(steps)
    steps.insert(0, 0)
    new = {j: p + j - 1 for j in range(1, r + 1)}
    modified = {e - t + j: j for j in range(1, t + 1)}
    terminals = {0}
    must_in, must_out = set(), {0}
    taken = defaultdict(list)
    hits = {j: set() for j in new}

    def add(length, path, index):
        check(length not in paths and len(set(path)) == len(path) == length + 1)
        paths[length] = path
        roots[length] = index

    def hit(label, j):
        check(label not in hits[j])
        hits[j].add(label)

    spare = [new[1]]
    for i in range(1, e + 1):
        j = modified.get(i)
        low = 2 * j + 1 if j else 0
        order, frozen = exceptional_order(r, low, rng)
        L = i + r - bool(j)
        for origin in rng.sample(range(p), p):
            def v(a):
                return (origin + a * steps[i]) % p

            ends = {v(0), v(L)}
            if not j:
                ends.add(v(1))
            if ends & (terminals | set(taken)):
                continue
            pool = {v(a) for a in range(1 if j else 2, L)} - terminals
            if len(pool) < r - 1:
                continue
            selected = []
            for index, (a, b) in enumerate(zip(order, order[1:])):
                lo, hi = sorted((a, b))
                marker = index in frozen or index + 1 in frozen
                usable = []
                for label in sorted(pool):
                    if (label in must_in and lo % 2) or (label in must_out and lo % 2 == 0):
                        continue
                    intervals = taken.get(label, ())
                    if marker and intervals:
                        continue
                    if any(fixed or not (hi < old_lo or old_hi < lo)
                           for old_lo, old_hi, fixed in intervals):
                        continue
                    usable.append(label)
                if not usable:
                    break
                reused = [label for label in usable if label in taken]
                label = rng.choice(reused or usable)
                selected.append((label, lo, hi, marker))
                pool.remove(label)
            if len(selected) == r - 1:
                break
        else:
            raise ArithmeticError("exceptional placement failed")
        terminals.update(ends)
        must_out.update(ends)
        old = [v(0)]
        for label, lo, hi, marker in selected:
            taken[label].append((lo, hi, marker))
            (must_in if lo % 2 == 0 else must_out).add(label)
            old.append(label)
        if not j:
            old.append(v(1))
        tail = [v(0)]
        for k, column in enumerate(order):
            tail.append(new[column])
            hit(old[k], column)
            if k + 1 < len(old):
                tail.append(old[k + 1])
                hit(old[k + 1], column)
        short = [v(a) for a in range(L + 1)]
        if j:
            short.append(new[2 * j])
            hit(v(L), 2 * j)
            spare.extend([v(L), new[2 * j + 1]])
        long = [v(a) for a in range(L, p)] + tail
        add(i + r, short, 0)
        add(p - i + r, long, 0)

    spare.append(0)
    for u, v0 in zip(spare, spare[1:]):
        hit(min(u, v0), max(u, v0) - p + 1)
    index = 2 * rng.randrange(t + 1)
    add(r, spare, index)
    # Map the free root in K_r to the new vertex rooted on the spare path.
    small = doubling(r, 1, 0)
    mapping = list(new.values())
    u = small[1][0]
    v0 = mapping.index(spare[index])
    mapping[u], mapping[v0] = mapping[v0], mapping[u]
    for k in range(2, r + 1):
        add(k - 1, [mapping[z] for z in small[k]], 0)
    return finish(p, r, rng, steps, roots, paths, hits, must_in, must_out, taken, add)


def finish(p, r, rng, steps, roots, paths, hits, must_in, must_out, taken, add):
    m, e = p // 2, 3 * r
    old_labels = set(range(p))
    used = {path[roots[i]] for i, path in paths.items()}
    check(len(used) == len(paths))
    check(not must_in & must_out)
    ordinary = range(e + 1, m + 1)
    check(all(len(hits[j]) == 2 * e + 1 for j in hits))
    anchors = sorted(must_in) + rng.sample(sorted(old_labels - must_in - must_out),
                                           len(ordinary) - len(must_in))
    rng.shuffle(anchors)
    origins = dict(zip(ordinary, anchors))
    S = set(anchors)
    arcs, longer = {}, {}
    allowed = {}
    for i in ordinary:
        L = i - r
        arcs[i] = [(origins[i] + a * steps[i]) % p for a in range(L + 1)]
        longer[i] = [(origins[i] - a * steps[i]) % p for a in range(p - L + 1)]
        short = list(reversed(arcs[i]))
        allowed[i + r] = [y for y in short[:1 + (i + r) // 2] if y not in used]
        allowed[p - i + r] = [y for y in longer[i][:1 + (p - i + r) // 2] if y not in used]
    assigned = assignment(allowed)
    singleton, = old_labels - used - set(assigned.values())
    add(0, [singleton], 0)
    tails = {i: [] for i in ordinary}
    excluded = {i: set(arcs[i]) for i in ordinary}
    for j in range(1, r + 1):
        check(not S & hits[j])
        S = old_labels - S - hits[j]
        check(len(S) == len(ordinary))
        choices = {i: sorted(S - excluded[i]) for i in ordinary}
        for row in choices.values():
            rng.shuffle(row)
        placement = assignment(choices)
        for i in ordinary:
            excluded[i].add(placement[i])
            tails[i].extend([p + j - 1, placement[i]])
    for i in ordinary:
        short = list(reversed(arcs[i])) + tails[i]
        long = longer[i]
        add(i + r, short, short.index(assigned[i + r]))
        add(p - i + r, long, long.index(assigned[p - i + r]))

    # Verify literal paths, independently of the column calculations.
    n = p + r
    unused_roots = set(range(n))
    seen = bytearray(n * n)
    count = 0
    for i in range(n):
        path = paths[i]
        unused_roots.remove(path[roots[i]])
        for a, b in zip(path, path[1:]):
            check(0 <= a < n and 0 <= b < n and a != b)
            k = min(a, b) * n + max(a, b)
            check(not seen[k])
            seen[k] = 1
            count += 1
    check(not unused_roots and count == n * (n - 1) // 2)
    return count, sum(len(records) - 1 for records in taken.values())


def main():
    doubling = run_path(str(Path(__file__).with_name("walecki.py")))["doubling"]
    print("hit-parity and slot-bias checks", *parity_controls())
    for r, p in [(3, 113), (5, 211), (7, 397), (9, 619), (11, 911), (13, 1213)]:
        counts = example(r, p, 20261216 + r, doubling)
        print("order", p + r, "edges", counts[0], "repeat uses", counts[1])


if __name__ == "__main__":
    main()
