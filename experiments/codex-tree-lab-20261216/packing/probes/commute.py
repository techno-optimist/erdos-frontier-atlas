#!/usr/bin/env python3
"""Check commuting half-graph strategies and the four-request obstruction."""

from collections import defaultdict
from functools import lru_cache
from itertools import combinations, permutations
import sys


def require(ok, message):
    if not ok:
        raise ValueError(message)


def edge(u, v):
    return (u, v) if u < v else (v, u)


def half(t):
    return frozenset((i, j) for j in range(2*t+1) for i in range(j) if i+j < 2*t+1)


def initial(t):
    return tuple(range(t)), tuple(range(2*t, t+1, -1)), t, t+1


def edges(state):
    centers, queue, a, b = state
    e = {edge(u, v) for u, v in combinations(centers, 2)}
    for i, u in enumerate(centers):
        e.update(edge(u, v) for v in queue[i:] + (a, b))
    return frozenset(e)


def move(state, symbol, after_path):
    centers, queue, a, b = state
    t = len(centers)
    if t == 1:
        return (), (), None, None
    if symbol == "A":
        return centers[1:], queue[1:], a, b
    z = centers[-1]
    if symbol == "P":
        return centers[:-1], queue[2:] + ((b,) if t >= 3 else ()), a, z
    if after_path:
        return centers[:-1], queue[1:], b, z
    return centers[:-1], queue[1:], z, b


def verify_tree(e, t, symbol):
    adj = defaultdict(set)
    for u, v in e:
        require(u != v, "loop")
        adj[u].add(v)
        adj[v].add(u)
    require(len(e) == 2*t and len(adj) == 2*t+1, "wrong tree size")
    order = [next(iter(adj))]
    seen = set(order)
    for x in order:
        order.extend(adj[x] - seen)
        seen.update(adj[x])
    require(len(seen) == len(adj), "disconnected move")
    if symbol == "A":
        require(max(map(len, adj.values())) == 2*t, "not a star")
    elif symbol == "P":
        require(max(map(len, adj.values())) == 2, "not a path")
    else:
        ok = any(len(ns) == t and all(len(adj[v]) == 2 for v in ns)
                 and all(len(adj[w]) == 1 for v in ns for w in adj[v] if w != u)
                 for u, ns in adj.items())
        require(ok, "not a subdivided star")


def one_path(q):
    require(edges(initial(q)) == half(q), "wrong half graph")
    layer = {(0, 0, 0): initial(q)}
    checked = 0
    for t in range(q, 0, -1):
        following = {}
        for key, state in layer.items():
            before = edges(state)
            for i, symbol in enumerate("ADP"):
                if i == 2 and key[2]:
                    continue
                target = key[:i] + (key[i]+1,) + key[i+1:]
                child = move(state, symbol, key[2])
                after = edges(child)
                require(after < before, "invalid residual")
                verify_tree(before - after, t, symbol)
                require(following.setdefault(target, child) == child, "order dependence")
                checked += 1
        layer = following
    return checked


def tree_on_exterior(pairs, kind):
    # Suppress the subdivision vertices. Accept a connected star or path.
    adj = defaultdict(set)
    for u, v in pairs:
        if v in adj[u]:
            return False
        adj[u].add(v)
        adj[v].add(u)
    if len(adj) != len(pairs) + 1:
        return False
    todo = [next(iter(adj))]
    seen = set(todo)
    for x in todo:
        todo.extend(adj[x] - seen)
        seen.update(adj[x])
    degree = max(map(len, adj.values()))
    return len(seen) == len(adj) and (degree == len(pairs) if kind == "D" else degree <= 2)


@lru_cache(maxsize=None)
def choices(g, t, kind):
    # All possible exterior pairs in each row, with no strictness or
    # half-graph condition on the resulting host. Labels below t are the
    # only possible subdivision vertices by the vertex-cover argument.
    options = [list(combinations((v for u, v in g if u == x and v >= t), 2))
               for x in range(t)]
    answers = set()

    def place(x, pairs, degrees):
        if x < 0:
            if tree_on_exterior(pairs, kind):
                removed = {(i, v) for i, pair in enumerate(reversed(pairs)) for v in pair}
                answers.add(g - removed)
            return
        for u, v in options[x]:
            if kind == "P" and max(degrees[u], degrees[v]) == 2:
                continue
            if kind == "D" and pairs and not any(
                    all(h in pair for pair in pairs) for h in (u, v)):
                continue
            degrees[u] += 1
            degrees[v] += 1
            place(x-1, pairs + [(u, v)], degrees)
            degrees[u] -= 1
            degrees[v] -= 1

    place(t-1, [], defaultdict(int))
    return frozenset(answers)


def rectangle(q):
    # One labelled residual at each prefix count, reachable from every
    # immediate predecessor by the prescribed shape. This searches all
    # strategies for the six permutations of D,D,P,P.
    states = {(0, 0): half(q)}
    cells = [(1, 0), (0, 1), (1, 1), (2, 0), (2, 1), (0, 2), (1, 2), (2, 2)]

    def fill(i):
        if i == len(cells):
            return True
        d, p = cells[i]
        t = q-d-p+1
        sets = []
        if d:
            sets.append(choices(states[d-1, p], t, "D"))
        if p:
            sets.append(choices(states[d, p-1], t, "P"))
        for residual in frozenset.intersection(*sets):
            states[d, p] = residual
            if fill(i+1):
                return True
        return False

    answer = fill(0)
    if answer:
        for word in set(permutations("DDPP")):
            d = p = 0
            for k, symbol in enumerate(word):
                before = states[d, p]
                d += symbol == "D"
                p += symbol == "P"
                after = states[d, p]
                require(after < before, "rectangle edge")
                verify_tree(before-after, q-k, symbol)
    choices.cache_clear()
    return answer


def diagonal(q):
    centers = tuple(range(q))
    x = tuple(range(q, 2*q+2)) + tuple(reversed(centers))
    cells = {}
    for i in range(1, q+1):
        m = q-i
        for j in range(m+1):
            z = m+1 if j == m else m+j+2
            cells[i, j] = {edge(i-1, x[j]), edge(i-1, x[z])}
    require(len(set.union(*cells.values())) == q*(q+1), "cells overlap")
    checked = 0
    for cap in (q, q-1):
        for r in range(cap):
            for s in range(cap-r):
                t = cap-r-s
                row = set.union(*(cells[r+1, j] for j in range(s, cap-r)))
                col = set.union(*(cells[i, s] for i in range(r+1, cap-s+1)))
                verify_tree(row, t, "A")
                verify_tree(col, t, "D")
                checked += 2
                if cap == q:
                    path = set.union(*(cells[q-j, j] for j in range(s, q-r)))
                    verify_tree(path, t, "P")
                    checked += 1
    return checked


def main():
    require(len(sys.argv) == 1, "usage: python3 commute.py")
    print("One-path transitions checked", sum(one_path(q) for q in range(1, 16)))
    print("Diagonal transitions checked", sum(diagonal(q) for q in range(1, 16)))
    for q in (4, 5, 6):
        ok = rectangle(q)
        print(f"Four-request rectangle, {2*q+1} vertices", ok)
        require(ok == (q < 6), "unexpected four-request outcome")


if __name__ == "__main__":
    main()
