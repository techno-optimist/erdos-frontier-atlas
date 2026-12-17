#!/usr/bin/env python3
"""Finite arithmetic for the distance-three lift. Python 3, standard library."""
from itertools import combinations


def require(ok, *context):
    if not ok:
        raise AssertionError(context)


def partitions(total, least=1):
    if total == 0:
        yield ()
    for first in range(least, total + 1):
        for tail in partitions(total - first, first):
            yield (first,) + tail


def possible(parts, goal):
    """All subset sums, retaining zero weights if present."""
    sums = {0}
    for weight in parts:
        require(weight >= 0, parts)
        sums.update([old + weight for old in sums])
    return goal in sums


def joined(parts, i, j, k):
    """Subtract one edge in each of i,j and group j with k (-1 = absent)."""
    q = list(parts)
    q[i] -= 1
    q[j] -= 1
    require(min(q) >= 0, parts, i, j)
    if k != -1 and k != j:
        q[j] += q[k]
        q[k] = 0
    require(sum(q) == 15, parts, i, j, k)
    return q


def split(parts, i, j, a):
    """Take a+1 with exactly one of two distinct marked colors."""
    others = [d for c, d in enumerate(parts) if c not in (i, j)]
    return any(possible(others, a + 1 - parts[t]) for t in (i, j))


def profiles(a):
    # A positive degree list records colors, including separate equal degrees.
    failures = set()
    count = paths = 0
    for p in partitions(17):
        if len(p) < 7:
            continue
        count += 1
        for i, j in combinations(range(len(p)), 2):
            if not split(p, i, j, a):
                failures.add((p, p[i], p[j]))
                require(len(p) == 7, a, p, i, j)
                # A leaf at the T2 endpoint requires degree >= 2 at the
                # other end of its marker. T2 serves as the first color.
                if max(p[i], p[j]) >= 2:
                    require(possible(joined(p, i, j, -1), a), a, p, i, j)
        for i, first in enumerate(p):
            if first < 2:
                continue
            # Shared color and one T2 endpoint a leaf in that color.
            require(possible(joined(p, i, i, -1), a), a, p, i)
            # u -> v -> w. Color i = vw, j = uw, k = uv.
            # i and j can coincide. k is distinct from i.
            for j in range(len(p)):
                for k in range(-1, len(p)):
                    if k == i:
                        continue
                    paths += 1
                    require(possible(joined(p, i, j, k), a), a, p, i, j, k)
    for p in partitions(15):
        if len(p) >= 7:
            require(possible(p, a), a, p)
    print(f"a={a}: {count} profiles, {paths} directed path tests")
    print("  split exceptions, with marked degrees")
    for p, left, right in sorted(failures):
        print(f"    {p}  {left},{right}")


def bound():
    maxima, tight = [], []
    for t in range(9):
        values = []
        k = int(t >= 7)
        for h in range(t + 1):
            for b in range(h + 1):
                for w in range(17 - t):
                    e = 16 - t - w
                    cap = min(17 - t, 9 + w // 2)
                    # ceil((n - 1 + k) / 2) = floor((n + k) / 2)
                    loss = (h - b) * ((h + e + k) // 2) + b * ((b + k) // 2)
                    total = 2 * cap + 16 * h - loss + 6 * (t - h) + 7 * e + 6 * w
                    values.append(total)
                    if total >= 170:
                        tight.append((t, h, b, w, total))
        maxima.append(max(values))
    print("maxima by t:", maxima)
    print("survivors (t,h,b,w,total):", tight)
    require(tight == [(8, 8, 4, 8, 170), (8, 8, 8, 0, 170)], tight)


if __name__ == "__main__":
    require(len(list(partitions(17))) == 297)
    require(len(list(partitions(15))) == 176)
    for goal in (4, 5):
        profiles(goal)
    bound()
    # Omitting equal-degree pairs removes genuine exceptions.
    require(not split((2, 2, 2, 2, 2, 2, 5), 0, 1, 4))
    print("PASS: arithmetic only")
