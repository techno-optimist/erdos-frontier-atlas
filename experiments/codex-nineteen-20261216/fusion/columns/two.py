"""Build the two-hub templates in two.md. Python 3.9+, standard library."""
from collections import Counter, defaultdict
from pathlib import Path
import runpy


radial = runpy.run_path(str(Path(__file__).with_name("radial.py")))
host, image = radial["host"], radial["image"]
need, inspect = radial["need"], radial["inspect"]


def table(d, b, c):
    W = d+b+c+1
    if d == 2 or c == b:
        return (1, [(0, b+1), (b+d-1, W-1), (c+1, c+d), (W-1, W)],
                [c+d])
    if c == b+1:
        return (2, [(1, b+2), (b+d, W), (b+1, b+d), (0, 1)],
                [b+2])
    if c == b+2:
        return (3, [(1, b+2), (b+d, W), (b+2, b+d+1), (0, 1)],
                [b+d+1])
    need(d == 3, "outside table")
    return (4, [(0, b+1), (b+2, W), (c+1, c+3), (b+1, b+2)],
            [c+2, c+3])


def degrees(graph):
    return Counter(i for edge in graph for i in edge)


def build(n, d, b, c):
    row, intervals, rev = table(d, b, c)
    big, small = host(n), host(n-2)
    K, buckets = degrees(big), defaultdict(list)
    for v in range(n):
        K[v] -= 1
        buckets[K[v]].append(v)
    L = dict(K)
    labels = []
    for lo, hi in intervals + [(j, j-1) for j in rev]:
        need(buckets[hi], "missing label")
        v = buckets[hi].pop()
        labels.append(v)
        L[v] = lo
    slots = defaultdict(list)
    for v, d0 in L.items():
        slots[d0].append(v)
    old, required = [], degrees(small)
    for i in range(n-2):
        need(slots[required[i]], "missing old label")
        old.append(slots[required[i]].pop())
    copy = image(small, old)
    need(len(set(old)) == n-2 and copy <= big, "host placement")
    need(all(degrees(copy)[v] == L[v] for v in labels), "changed degrees")
    diff = big-copy
    y, x, u, z = labels[:4]
    triangle = {tuple(sorted(edge)) for edge in ((x, y), (x, u), (y, u))}
    need(triangle <= diff, "no triangle")
    deg = degrees(diff)
    adjacent = {i+j-z for i, j in diff if z in (i, j)}
    if row == 4:
        need(adjacent == {x, u}, "fourth row")
        discard = x
    else:
        partner = y if row == 1 else x
        need(len(adjacent) == 2 and partner in adjacent, "attachment")
        discard, = adjacent-{partner}
        need(deg[discard] == 1, "not a leaf")
    extra = {tuple(sorted(edge)) for edge in ((x, y), (z, discard))}
    inspect(diff-extra, n, d, (b, c))
    return row


def main():
    totals = Counter()
    excluded = []
    for n in range(7, 41):
        for d in range(2, n-4):
            for b in range(1, (n-3-d)//2+1):
                c = n-3-d-b
                if b <= d+1:
                    radial["construction"](n, d, (b, c))
                    totals[0] += 1
                elif d <= 3 or c-b <= 2:
                    totals[build(n, d, b, c)] += 1
                else:
                    excluded.append((n, d, b, c))
    need(excluded[0] == (22, 4, 6, 9), "first exclusion")
    print("Through 40, strict placements", totals[0],
          "table rows", [totals[i] for i in range(1, 5)])
    print("First exclusion by formula", excluded[0])


if __name__ == "__main__":
    main()
