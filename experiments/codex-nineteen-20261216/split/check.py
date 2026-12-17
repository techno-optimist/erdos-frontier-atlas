"""Test the fixed split lemma by direct edge packing, standard library only."""
import argparse
from functools import lru_cache
from itertools import combinations


def schedules(count, used=0):
    """One word per set partition, in order of first occurrence."""
    if not count:
        yield ()
        return
    for color in range(used + 1):
        for suffix in schedules(count - 1, max(color + 1, used)):
            yield (color,) + suffix


def pack(word, *probes, defect=False):
    """Literal placement of paths and stars.

    Use every vertex and edge of the colored K_n as a candidate. No assumption
    about where the centers, leaves, path ends or smaller trees must go.
    """
    n = len(word) + 1
    masks = [0] * (max(word) + 1)
    adj = [[] for _ in range(n)]
    for i in range(1, n):
        for j in range(i):
            edge = 1 << (i * (i - 1) // 2 + j)
            masks[word[i - 1]] |= edge
            adj[i].append((edge, j))
            adj[j].append((edge, i))

    def paths(at, left, visited, edges):
        if not left:
            yield edges
            return
        for bit, v in adj[at]:
            if edges & bit and not (visited >> v) & 1:
                yield from paths(v, left - 1, visited | (1 << v), edges ^ bit)

    @lru_cache(None)
    def place(k, edges):
        if k == 1:
            return edges == 0
        usable = edges & masks[word[k - 2]]
        for v in range(n):
            if k in probes:
                for rest in paths(v, k - 1, 1 << v, usable):
                    if place(k - 1, (edges ^ usable) | rest):
                        return True
            else:
                incident = [bit for bit, _ in adj[v] if usable & bit]
                for star in combinations(incident, k - 1):
                    if place(k - 1, edges ^ sum(star)):
                        return True
        return False

    answer = place(n, sum(masks) ^ int(defect))
    place.cache_clear()
    return answer


def predict(word, k):
    while k >= 4:
        if word[k - 2] == word[k - 3]:
            k -= 1
        elif word[k - 2] == word[k - 4]:
            k -= 2
        else:
            return False
    return True


def bell(count):
    row = [1]
    for _ in range(count):
        new = [row[-1]]
        for entry in row:
            new.append(new[-1] + entry)
        row = new
    return row[0]


def check(condition, context):
    if not condition:
        raise ValueError(context)


def run(n, mixed):
    total = good = separated = top = rejected = 0
    for w in schedules(n - 1):
        total += 1
        check(pack(w), ('all stars', w))
        outcomes = [pack(w, k) for k in range(4, n + 1)]
        check(outcomes == [predict(w, k) for k in range(4, n + 1)], (w, outcomes))
        rejected += outcomes.count(False)
        good += all(outcomes)
        if mixed:
            largest = {color: i for i, color in enumerate(w, 2)}
            check(pack(w, *largest.values()) == all(outcomes), ('largest', w))
            if all(outcomes):
                for bits in range(1 << max(0, n - 3)):
                    probes = [k for k in range(4, n + 1) if bits >> (k - 4) & 1]
                    check(pack(w, *probes), ('mixed', w, probes))
        if n >= 3 and w[-1] != w[-2]:
            separated += 1
            if mixed:
                check(pack(w, n, n - 1) == all(outcomes[-2:]), ('paired', w))
            if all(outcomes[-2:]):
                top += 1
                check(w == tuple(i % 2 for i in range(n - 1)), ('top two', w))
    check((total, good, top) == (bell(n - 1), n - 1, int(n >= 3)), n)
    print(n, total, good, separated, top, rejected, flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--through', type=int, default=8, choices=range(2, 11))
    parser.add_argument('--single', action='store_true', help='skip simultaneous paths')
    args = parser.parse_args()
    check(not pack((0, 1, 0), 4, defect=True), 'missing edge')
    check(not pack((0, 0, 1), 4), 'two forced leaves')
    check(pack((0, 0, 1, 0), 5) and not pack((0, 0, 1, 0), 4), 'one probe only')
    print('n partitions passed separate passed_top_two failed_lists')
    for order in range(2, args.through + 1):
        run(order, not args.single)
    print('partitions of 18 sizes', bell(18))
