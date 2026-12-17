"""Construct the allowed shapes in the changed host. Python 3.9+."""
from collections import Counter
from pathlib import Path
import runpy


reader = runpy.run_path(str(Path(__file__).with_name("radial.py")))
host, image, need, inspect = (reader[k] for k in ("host", "image", "need", "inspect"))


def deg(g):
    return Counter(i for edge in g for i in edge)


def perm(g, move):
    return {tuple(sorted(move.get(i, i) for i in e)) for e in g}


def center_first(n, d, loads):
    chain, total = [0], 0
    for part in (d+1, *reversed(loads)):
        total += part
        chain.append(total + int(2*total > n-2))
    inverse = dict(zip(chain[1:], chain))
    old = [inverse.get(v, v) for v in range(1, n-1)]
    need(len(set(old)) == n-2, "strict injection")
    copy = image(host(n-2), old)
    tree = host(n)-copy
    degree = deg(tree)
    leaves = [v for v in range(1, n) if (0, v) in tree and degree[v] == 1]
    need(len(leaves) >= 2 and leaves[-1] == n-1, "center leaves")
    tree -= {(0, v) for v in leaves[-2:]}
    return copy, tree, "center"


def boundary(n, d, loads):
    W = n-2
    partial = [sum(loads[:i]) for i in range(1, len(loads)+1)]
    bands = ([(0, 1), (1, partial[1]), (2, 3), (3, 2)] +
             list(zip(partial[1:], partial[2:])) +
             [(partial[-1], W-2), (W-2, W)])
    graph = host(n)
    starts = deg(graph)
    L = [starts[i]-1 for i in range(n)]
    for p, r in bands:
        v = p + int(2*p > W)
        need(L[v] == W-p, "interval start")
        L[v] = W-r
    order = sorted(range(n), key=lambda i: -L[i])
    copy = image(host(n-2), order[:n-2])
    got = deg(copy)
    need(L == [got[i] for i in range(n)], "copy degrees")
    diff = graph-copy
    spare = {(0, n-3), (1, n-3)}
    need(spare | {(0, n-1), (1, n-2)} <= diff, "boundary edges")
    tree = (diff - spare - {(0, n-1)}) | {(2, n-1)}
    return copy, tree, "tie"


def build(n, d, loads):
    P = sum(loads[:-1])
    if P <= d:
        copy, tree, kind = center_first(n, d, loads)
    elif P == d+1 and loads[0] == 2:
        copy, tree, kind = boundary(n, d, loads)
    else:
        return None
    move = {0: 1, 1: 2, 2: 0}
    copy, tree = perm(copy, move), perm(tree, move)
    changed = (host(n) - {(0, n-2)}) | {(2, n-2)}
    need((copy | tree) <= changed and not copy & tree, "overlap or nonedge")
    need(len(changed - copy - tree) == 2, "spares")
    inspect(tree, n, d, loads)
    return kind


def main():
    cases = Counter()
    new_obstructions = []
    for n in range(15, 36):
        for d, b in reader["candidates"](n):
            if len(b) < 4 or b[0] < 2:
                continue
            kind = build(n, d, b)
            if kind is None:
                if sum(b[:-1]) == d+1:
                    new_obstructions.append((n, d, b))
            else:
                cases[kind] += 1
    need(new_obstructions[0] == (23, 8, (3, 3, 3, 3)), "first changed tie")
    print("Through 35, center first", cases["center"], "ties", cases["tie"])
    print("First exclusion beyond the ordinary-host bound", new_obstructions[0])


if __name__ == "__main__":
    main()
