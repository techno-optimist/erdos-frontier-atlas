#!/usr/bin/env python3
"""Additional finite tests for bridge.md. Run with python3 -B bridge.py."""
from itertools import combinations

from check import joined, partitions, possible, require, split


def dual(p, a, left, right):
    # u -> z -> y. The first two labels are outside {r,s}.
    # A = uz, B = zy and C = uy. Absent A is represented by -1.
    failures = set()
    for B, degree in enumerate(p):
        if degree < 2:
            continue
        for C in range(len(p)):
            for A in range(-1, len(p)):
                if A in (B, C):
                    continue
                if possible(joined(p, B, C, A), a):
                    continue
                adjusted = list(p)
                adjusted[B] -= 1
                if A >= 0:
                    adjusted[A] -= 1
                # It suffices to leave A unselected when absent.
                if split(adjusted, left, right, a - 1):
                    continue
                require(A in (left, right), a, p, left, right, A, B, C)
                failures.add((p[A], p[B], p[C]))
    return failures


def marks(a):
    # A matching degree allows the separate fusion construction.
    excluded = {3: 5, 6: 11}[a]
    output = set()
    for p in partitions(17):
        if len(p) < 7 or excluded in p:
            continue
        for i, d in enumerate(p):
            if d >= 2 and not possible(joined(p, i, i, -1), a):
                require(a == 6 and d == 2 and len(p) == 7, a, p, i)
                output.add((p, (d,), ()))
        for i, j in combinations(range(len(p)), 2):
            if split(p, i, j, a):
                continue
            pair = p[i], p[j]
            if len(p) > 7:
                require(a == 6 and p == (1,) * 7 + (10,) and pair == (1, 1), p)
            if min(pair) >= 2:
                # A leaf at a terminal would solve via color 2 first.
                require(possible(joined(p, i, j, -1), a), a, p, pair)
                # Rule 3 if y is the endpoint of the order-three tree.
                for B, d in enumerate(p):
                    if d == 1:
                        for C in range(len(p)):
                            if C != B:
                                require(possible(joined(p, B, C, B), a), a, p, B, C)
            # With goal 6, neither terminal supports a leaf after the
            # preliminary count, so only pairs with both entries >= 2 remain.
            failures = dual(p, a, i, j) if a == 3 or min(pair) >= 2 else set()
            output.add((p, pair, tuple(sorted(failures))))
    print(f"a={a}: degree list, marks, unresolved directed triples (if tested)")
    for row in sorted(output):
        print(" ", *row)


def six_preliminary():
    # T2 second. p lists only degrees outside T2.
    for p in partitions(16):
        large = sum(d >= 2 for d in p)
        for i in range(len(p)):
            q = list(p)
            q[i] -= 1
            if large >= 5:
                # Degree-two tie, with a loss of one in its color.
                if p[i] >= 2:
                    require(possible(q, 6), p, i)
            for j in range(-1, len(p)):
                if j == i:
                    continue
                weights = q.copy()
                if j >= 0:
                    weights[i] += weights[j]
                    weights[j] = 0
                if not possible(weights, 6):
                    require(large <= 5 and len(p) + 1 <= 8, p, i, j)
                    require(large < 5 or len(p) + 1 <= 6, p, i, j)
    for p in partitions(15):
        if sum(d >= 2 for d in p) >= 5:
            require(possible(p, 6), p)

    # f = number of terminals supporting a leaf.
    maxima = []
    for t in range(9):
        row = []
        for f in range(3 if t <= 5 else 1):
            S = (2 - f) * (17 - t) + f * (6 if t == 5 else 8)
            k = int(t >= 5)
            best = 0
            for h in range(t + 1):
                for b in range(h + 1):
                    cost = (h - b) * ((h + k) // 2) + b * ((b + k) // 2)
                    total = S + 16*h - cost + 8*(t-h) + 7*(16-t) + 8*(f == 2)
                    best = max(best, total)
            if t < 5 or f:
                require(best < 170, t, f, best)
            row.append(best)
        maxima.append(row)
    print("a=6 preliminary maxima by t, then f:", maxima)


def main_bound():
    survivors = []
    maxima = []
    for t in range(9):
        best = 0
        for h in range(t + 1):
            for b in range(h + 1):
                for w in range(17 - t):
                    m = 16 - t - w
                    # p(r),p(s) >= t+1 and <= 17-t.
                    for excess in range(2*(16-2*t) + 1):
                        S = 2*(17-t) - excess
                        if S > 2*(9 + w//2):
                            continue
                        k = int(t >= 7)
                        q = max(0, m - 2 - excess)
                        loss = (h - b) * ((h + q + k)//2) + b * ((b + k)//2)
                        total = S + 16*h - loss + 8*(t-h) + 7*m + 6*w
                        best = max(best, total)
                        if total >= 170:
                            require(t == h == 8 and S == 18, t, h, b, w, S)
                            survivors.append((b, m, total))
        maxima.append(best)
    print("maxima by t:", maxima)
    print("survivors (b,m,total):", survivors)
    for b, m, total in survivors:
        if m == 8:
            continue  # the order-three argument
        q = max(0, m - 2)
        require(b % 2 == 0 or total == 170)
        if total == 170:
            # For odd b a vertex without arrows has one spare incidence.
            require(q % 2 == 0)
            require((8-b)*max(0, b-1-q) > b*(b % 2), b, m, total)
        else:
            require(b == 4 and q == 0 and total <= 172, b, m, total)


if __name__ == "__main__":
    for goal in (3, 6):
        for p in partitions(15):
            if len(p) >= 7:
                require(possible(p, goal), goal, p)
        marks(goal)
    six_preliminary()
    main_bound()
    print("PASS: arithmetic only")
