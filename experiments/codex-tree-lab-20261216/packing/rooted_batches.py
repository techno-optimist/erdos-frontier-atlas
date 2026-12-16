"""Unequal-arm assignment and inverse in rooted-batches.md. Run python3 -IB rooted_batches.py."""

from collections import Counter
from itertools import combinations
from math import factorial
from random import Random
from typing import NamedTuple


class Row(NamedTuple):
    center: int
    spokes: tuple
    marks: tuple
    arms: tuple


def check(condition):
    if not condition:
        raise ArithmeticError("batch construction failed")


def counts(d, schedule):
    table = {}
    for j, batch in enumerate(schedule):
        for i in batch:
            table[i] = tuple(sum(h >= d - len(b) and b[h-d] < i
                                 for b in schedule[:j]) for h in range(d))
    return table


def recover(d, table):
    seq = []
    for i in sorted(table):
        k = sum(table[i])
        if not 0 <= k <= len(seq):
            return None
        seq.insert(k, i)
    batches = [tuple(seq[j:j + d]) for j in range(0, len(seq), d)]
    if any(len(b) != d or tuple(sorted(b, reverse=True)) != b for b in batches):
        return None
    return batches if counts(d, batches) == table else None


def construct(d, schedule, leaf):
    """Use the original row numbers throughout. Host labels are 1,...,n."""
    rows, spare = {}, []
    for batch in [tuple(range(d, 1, -1))] + list(reversed(schedule)):
        size = len(rows) + 1 if spare else 0
        q = len(batch) if spare else d
        fresh = list(range(size + 1, size + q + 1))
        taken = [set() for _ in fresh]
        for i, row in list(rows.items()):
            grow = tuple((d-q+j, fresh[j]) for j, k in enumerate(batch) if i > k)
            for h, v in grow:
                taken[h-d+q].add(row.marks[h])
            rows[i] = row._replace(arms=row.arms + grow)
        roots = [None] * len(batch)
        free = spare[0] if spare else d
        for j in reversed(range(len(batch))):
            i = batch[j]
            if leaf[i]:
                roots[j], free = free, fresh[j]
            else:
                roots[j] = fresh[j]
            spokes = tuple(sorted(set(range(1, size + 1)) - taken[j])) + tuple(fresh[j + 1:])
            marks = tuple(roots[j:] + spare[1:d-q+j+1])
            rows[i] = Row(fresh[j], spokes, marks, ())
        spare = ([free] + roots + spare[1:])[:d]
    return rows, spare


def verify(d, schedule, leaf):
    n = d + sum(map(len, schedule))
    labels = set(range(1, n + 1))
    table = counts(d, schedule)
    if all(len(b) == d for b in schedule):
        check(recover(d, table) == schedule)
    rows, spare = construct(d, schedule, leaf)
    check(set(rows) == labels - {1})
    edges = Counter()
    columns = [set() for _ in range(d)]
    for i, row in rows.items():
        base = {row.center, *row.spokes}
        check(len(base) == len(row.spokes) + 1)
        check(len(row.marks) == len(set(row.marks)) == min(d, i - 1))
        check(set(row.marks) <= base)
        check((row.center != row.marks[0]) == leaf[i])
        check(row.center not in row.marks[1:])
        check(len({*base, *(v for j, v in row.arms)}) == len(base) + len(row.arms) == i)
        for j, v in enumerate(row.marks):
            columns[j].add(v)
        for v in row.spokes:
            edges[tuple(sorted((row.center, v)))] += 1
        verified = [0] * d
        for j, v in row.arms:
            edges[tuple(sorted((row.marks[j], v)))] += 1
            verified[j] += 1
        check(tuple(verified) == table.get(i, (0,) * d))
    check(edges == Counter(combinations(range(1, n + 1), 2)))
    for j, col in enumerate(columns):
        check(len(col) == n - j - 1 and labels - col == set(spare[:j + 1]))


def schedules(d, pool):
    if not pool:
        yield []
    for b in combinations(sorted(pool, reverse=True), d):
        for tail in schedules(d, pool - set(b)):
            yield [b] + tail


def main():
    rng = Random(20261216)
    for d, n in [(2, 10), (3, 12), (4, 12)]:
        total = 0
        for schedule in schedules(d, set(range(d + 1, n + 1))):
            verify(d, schedule, [True] * (n + 1))
            verify(d, schedule, [bool(rng.randrange(2)) for _ in range(n + 1)])
            total += 1
        check(total == factorial(n - d) // factorial(d) ** (n // d - 1))
        print("d", d, "n", n, "batches", total, "placements", total * 2)
    example = [(15, 9, 4), (14, 8, 5), (13, 10, 7), (12, 11, 6)]
    table = counts(3, example)
    check(table[10] == (0, 2, 2) and table[6] == (0, 0, 2))
    check(recover(3, {**table, 6: (0, 1, 1)}) is None)
    verify(3, example, [True] * 16)
    print("example and perturbed counts checked")
    count = 0
    for d in range(2, 11):
        for n in range(d, d + 52):
            pool = list(range(d + 1, n + 1))
            rng.shuffle(pool)
            schedule = []
            while pool:
                k = rng.randint(1, d)
                schedule.append(tuple(sorted(pool[:k], reverse=True)))
                del pool[:k]
            verify(d, schedule, [bool(rng.randrange(2)) for _ in range(n + 1)])
            count += 1
    print("variable batches", count)


if __name__ == "__main__":
    main()
