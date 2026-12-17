#!/usr/bin/env python3
"""Subset sums and occurrence bounds in one_leaf.md. Standard library only."""
from itertools import combinations

from check import joined, partitions, possible, require, split


def allowed(p, a):
    # Either omitted degree gives the preliminary fusion at one end.
    return a + 2 not in p and 17 - a not in p


def bad_leaf_degrees(p, left, right, a):
    # After replacing u by x in color A, that color has one fewer
    # transferable edge. Taking xu or yu in color 2 adjusts the load by one.
    bad = []
    for A, d in enumerate(p):
        if d < 2:
            continue
        q = list(p)
        q[A] -= 1
        if not any(split(q, left, right, size - 1) for size in (a, a+1)):
            bad.append((d, A in (left, right)))
    return tuple(bad)


def profiles(a):
    threshold = 7 if a == 2 else 9
    print(f"goal {a}")
    count, paths, pendants = 0, 0, 0
    table = set()
    for p in partitions(17):
        if not allowed(p, a):
            continue
        if len(p) >= threshold:
            count += 1
            for i in range(len(p)):
                for j in range(len(p)):
                    if i != j:
                        if a == 7 or len(p) >= 8:
                            # u-z-y in one color i, second mark uy in j.
                            pendants += 1
                            require(possible(joined(p, i, j, i), a), a, p, i, j)
                    if p[i] >= 2:
                        for k in range(-1, len(p)):
                            if k in (i, j):
                                continue
                            paths += 1
                            require(possible(joined(p, i, j, k), a), a, p, i, j, k)
        if len(p) < 7:
            continue
        if a == 2 or len(p) >= 8:
            for i, d in enumerate(p):
                if d >= 2:
                    require(possible(joined(p, i, i, -1), a), a, p, i)
        for i, j in combinations(range(len(p)), 2):
            if split(p, i, j, a):
                continue
            bad = bad_leaf_degrees(p, i, j, a)
            table.add((p, (p[i], p[j]), bad))
            if a == 2:
                require(len(p) <= 9, p)
                if max(p[i], p[j]) >= 2:
                    require(possible(joined(p, i, j, -1), a), p, i, j)
                if len(p) >= 8:
                    require(p[i] >= 2 and p[j] >= 2, p)
                    if bad:  # support still possible
                        require(p.count(1) >= (5 if len(p) == 8 else 7), p)
                        if len(p) == 8 and p.count(1) == 5:
                            require(p == (1,)*5 + (2, 5, 5) and p[i] == p[j] == 5, p)
            else:
                if len(p) >= 8:
                    require(p == (1,)*5 + (2, 2, 8) and p[i] == p[j] == 2, p)
                    require(not bad and possible(joined(p, i, j, -1), a), p, i, j)
                if min(p[i], p[j]) >= 2:
                    # Each allowed supporting color must also use the
                    # indicated number of terminal edges.
                    require(sum(d - marked for d, marked in bad) <= 2, p, bad)
    for row in sorted(table):
        print(" ", *row)
    print(f"{count} high profiles, {paths} paths, {pendants} pendant tests")


def endpoints():
    for p in partitions(15):
        if len(p) >= 7:
            require(possible(p, 2), p)
    for p in partitions(16):
        if not allowed(p, 7):
            continue
        large = sum(x >= 2 for x in p)
        size = len(p) + 1  # adding T2
        for i in range(len(p)):
            q = list(p)
            q[i] -= 1
            if p[i] >= 2 and (large >= 6 or size >= 10):
                require(possible(q, 7), p, i)
            # Terminal receives a path with T2 second.
            for j in range(-1, len(p)):
                if i == j:
                    continue
                weights = q.copy()
                if j >= 0:
                    weights[i] += weights[j]
                    weights[j] = 0
                if not possible(weights, 7):
                    require(size <= 9 and large <= 6, p, i, j)
                    if large == 6:
                        require(size <= 7, p, i, j)


def bound_two():
    maxima, tight = [], []
    for t in range(9):
        best = 0
        for h in range(t+1):
            for b in range(h+1):
                for w in range(16-t+1):
                    e = 16-t-w
                    weak = w+t-h
                    cap = 7 + (weak >= 5) + (weak >= 7)
                    for u in range(e+1):
                        for k in range(int(t >= 7), 2):
                            M = min(17-t if k else 7, 9+w//2)
                            loss = (h-b)*((h+e+k)//2) + b*((b+u+k)//2)
                            total = 2*M + 16*h - loss + 6*(t-h+w) + 9*u + cap*(e-u)
                            best = max(best, total)
                            if total >= 170:
                                require(total == 170 and t == h and k == 1 and u == 0)
                                tight.append((t, b, w, e, cap))
        maxima.append(best)
    print("goal 2 maxima:", maxima)
    print("goal 2 equality (t,b,w,e,cap):", tight)
    require(tight == [(6, 6, 5, 5, 8), (7, 6, 5, 4, 8),
                      (8, 4, 6, 2, 8), (8, 4, 8, 0, 9),
                      (8, 6, 5, 3, 8), (8, 6, 6, 2, 8),
                      (8, 8, 0, 8, 7)])


def ceil_div(x, y):
    return -(-x // y)


def bound_seven():
    maxima = []
    for t in range(9):
        best = 0
        for h in range(t+1):
            for b in range(h+1):
                s = h-b
                for S in range(2*(t+1), 2*(17-t)+1):
                    k = int(t >= 6 or S >= 19)
                    maybe_support = (t <= 5 and S <= 26-t) or (t == 6 and S <= 18)
                    for w in range(17-t):
                        for u in range(17-t-w):
                            m = 16-t-w-u
                            e = 0 if maybe_support else max(0, m-(16-2*t))
                            for J in range(b*s+1):
                                supports = max(
                                    s * ((h+u+k)//2),
                                    ceil_div(s*(3*(h-1)+2*k)+J, 6))
                                others = max(
                                    b * ((b+u+k)//2),
                                    ceil_div(b*(h+u-1+k)-J, 2))
                                all_high = ceil_div(h*(h+u-1+k)-J + e*max(0, h-2), 2)
                                loss = max(supports + others, all_high)
                                total = S + 16*h - loss + 8*(t-h+u) + 7*m + 6*w
                                best = max(best, total)
        maxima.append(best)
        require(best < 170, t, best)
    print("goal 7 maxima:", maxima)


if __name__ == "__main__":
    profiles(2)
    profiles(7)
    endpoints()
    bound_two()
    bound_seven()
    print("PASS: arithmetic only")
