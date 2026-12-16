"""Build the even-order family from rooted-even.md. Run python3 -IB rooted_even.py."""

from itertools import product
from pathlib import Path
from random import Random
import runpy

TOOLS = runpy.run_path(str(Path(__file__).resolve().with_name("path_offsets.py")))
LIFTS = TOOLS["LIFTS"]
PATHS = TOOLS["PATHS"]


def check(ok):
    if not ok:
        raise ArithmeticError("even-order construction failed")


def choose(m, p, v):
    """Return displacements for the even-order fragments. m >= 7."""
    d = list(v)
    if m % 2:
        need = -sum(d) % m
        if need == 1:
            d[2] += 2
            d[m - 1] += m - 1
        elif need:
            d[need] += need
    else:
        r = m // 2
        excluded = r + (0, -1, 1)[p - 1]
        for a in range(1, m):
            if a != r and v[a] == excluded:
                d[a] += a
        need = sum(d) % r
        for j in range(r - 2, 0, -1):
            if j <= need:
                d[m - j] += m - j
                need -= j
        check(not need)
        if sum(d) % m:
            d[r] += r
        check(d[1:].count(excluded) <= 1)
    check(sum(d) % m == 0 and all(z in (v[a], v[a] + a) for a, z in enumerate(d)))
    check(p != 3 or v[1] != 0 or d[1] == 0)
    return d


def pack(positions, p):
    """One-based order indexing, zero-based positions. Odd roots are p-1 from an end."""
    n = len(positions) - 1
    m = n // 2
    check(n == 2 * m and m and 1 <= p <= 3)
    check(all(0 <= positions[i] < i for i in range(1, n + 1)))
    check(all(positions[2*a+1] in (p-1, 2*a+1-p) for a in range(1, m)))
    if m <= 6:
        answer = PATHS["even_roots"](positions)
        check(answer is not None)
        return answer

    v = []
    for a in range(m):
        r = positions[n - 2*a]
        even = r if r % 2 == 0 else n - 2*a - 1 - r
        v.append(even // 2)
    d = choose(m, p, v)
    starts = TOOLS["assign"](d)
    specs, equations = [], []
    count = [0] * (m*m)
    for a, i in enumerate(starts):
        t = n - 2*v[a] if d[a] == v[a] else 2*a + 1 + 2*v[a]
        q = min(t, n + 1 - t)
        path = [LIFTS["projected"](m, i, j) for j in range(1, m + 1)]
        check(path[q-1] == (i + d[a]) % m)
        edges = []
        for x, y in zip(path, path[1:]):
            key = min(x, y) * m + max(x, y)
            edges.append((key, count[key]))
            count[key] += 1
        specs.append((path, edges, t, q))
        if a:
            check(t != p)
            left, right = sorted((p, q))
            bit = 1 ^ (t > m)
            keys = []
            for key, complement in edges[left-1:right-1]:
                keys.append(key)
                bit ^= complement
            if keys:
                equations.append((keys, bit))
            else:
                check(not bit)
    check(all(z in (0, 2) for z in count))
    values = LIFTS["tree_solve"](m, equations)
    results = {}
    for a, (path, edges, t, q) in enumerate(specs):
        changes = [0]
        for key, complement in edges:
            changes.append(changes[-1] ^ values[key] ^ complement)
        start = changes[q-1] ^ (t > m)
        first = [x + m * (start ^ bit) for x, bit in zip(path, changes)]
        row = first + [(x + m) % n for x in first[::-1]]
        check(row[t-1] < m)
        if a:
            check(row[p-1] >= m)
            piece = row[:2*a+1]
            results[len(piece)] = piece if positions[len(piece)] == p-1 else piece[::-1]
        piece = row[2*a:]
        results[len(piece)] = piece if positions[len(piece)] == t-1-2*a else piece[::-1]
    return PATHS["finish"](positions, results)


def main():
    total = 0
    for m in range(1, 8):
        for p in (1, 2, 3):
            for evens in product(*(range(j) for j in range(1, m + 1))):
                pos = [None, 0]
                for a, root in enumerate(evens):
                    if a:
                        pos.append(p-1)
                    pos.append(root)
                pack(pos, p)
                total += 1
    print("all even-order roots through n=14, per-p cases", total)

    assignments = 0
    for v in product(*(range(8 - a) for a in range(8))):
        for p in (1, 2, 3):
            choose(8, p, v)
            assignments += 1
    print("all displacement lists at n=16, per-p cases", assignments)

    rng = Random(20261216)
    total = 0
    for m in [*range(8, 41), 64, 81, 100]:
        for p in (1, 2, 3):
            for _ in range(3):
                pos = [None, 0]
                for a in range(m):
                    if a:
                        pos.append(rng.choice([p-1, 2*a+1-p]))
                    pos.append(rng.randrange(2*a+2))
                pack(pos, p)
                total += 1
    print("additional seeded placements", total)


if __name__ == "__main__":
    main()
