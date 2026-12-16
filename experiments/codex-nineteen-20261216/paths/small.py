"""All split hosts with at most four high vertices, ignoring isolates."""
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import after, capacity, paths, strategy


def need(test, message):
    if not test:
        raise ValueError(message)


def families(size):
    """Start with enough low labels for disjoint rows. Only multiplicities
    within previously indistinguishable labels matter for the next row."""
    bound = size * (size + 3) // 2

    def extend(rows):
        if len(rows) == size:
            yield rows
            return
        same = {}
        for i in range(bound):
            pattern = tuple(bool(x & (1 << i)) for x in rows)
            same.setdefault(pattern, []).append(1 << i)
        classes = list(same.values())

        def choose(j, left, mask):
            if not left:
                yield from extend(rows + (mask,))
            elif j < len(classes):
                group = classes[j]
                for take in range(min(left, len(group)) + 1):
                    yield from choose(j + 1, left - take, mask | sum(group[:take]))

        yield from choose(0, len(rows) + 2, 0)

    yield from extend(())


def supports(rows, path_orders):
    if not rows:
        return True
    k = 2 * len(rows) + 1
    if k not in path_orders:
        return supports(rows[:-1], path_orders)
    return any(supports(after(rows, p), path_orders) for p in paths(rows))


def count(m):
    hist = Counter()
    keys = set()
    for f in families(m):
        key = tuple(sorted(sum(((x >> i) & 1) << j for j, x in enumerate(f))
                           for i in range(m * (m + 3) // 2)))
        need(key not in keys, 'duplicate family')
        keys.add(key)
        n = sum(bool(x) for x in key)
        hist[n, 'total'] += 1
        singles = all(supports(f, {k}) for k in range(3, 2 * m + 2, 2))
        if not singles:
            continue
        hist[n, 'single'] += 1
        both = m < 4 or supports(f, {9, 7})
        online = strategy(f) is not None
        need(both == online, ('unexpected combination', f))
        if online:
            hist[n, 'every'] += 1
        elif not capacity(f, 2):
            hist[n, 'bound'] += 1
    columns = ('total', 'single', 'every', 'bound')
    total = tuple(sum(v for (_, col), v in hist.items() if col == k) for k in columns)
    if m == 4:
        for n in range(5, 15):
            print('low labels', n, *(hist[n, col] for col in columns))
            if n < 8:
                need(hist[n, 'single'] == hist[n, 'every'], 'earlier failure')
    print('clique', m, *total)
    return total


if __name__ == '__main__':
    sample = (3, 13, 60, 205)
    need([sum(1 for _ in paths(sample[:j])) for j in range(1, 5)] == [1, 2, 6, 12],
         'single-path counts')
    need(not capacity(sample, 2) and not supports(sample, {9, 7}), 'two paths')
    for m, expected in enumerate((1, 3, 29, 1017), 1):
        totals = count(m)
        need(totals[0] == expected, 'family count')
        if m == 4:
            need(totals == (1017, 429, 366, 59), 'summary')
