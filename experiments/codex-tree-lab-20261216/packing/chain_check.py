"""Independent verification of strict recognition by direct residual search."""
import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

import chain


def key(n, edges):
    """Root at the center(s) found by peeling leaves. Return nested tuples."""
    adj = chain.neighbours(n, edges)
    left = set(range(n))
    while len(left) > 2:
        remove = {v for v in left if sum(w in left for w in adj[v]) <= 1}
        if not remove:
            raise ValueError("cycle")
        left -= remove

    def rooted(v, parent):
        return tuple(sorted(rooted(u, v) for u in adj[v] if u != parent))

    return min(rooted(v, None) for v in left)


def catalogue(n):
    """Rows appear in order of first discovery by leaf attachment."""
    out = [[]]
    for k in range(2, n+1):
        rows = {}
        for t in out:
            for i in range(k-1):
                new = t + [(i, k-1)]
                rows.setdefault(key(k, new), new)
        out = list(rows.values())
    return out


def direct(n):
    """Exhaust every H_(n-2) injection, without quotienting its automorphisms."""
    host = {(i, j) for i in range(n) for j in range(i+1, n) if i+j < n}
    small = {(i, j) for i in range(n-2) for j in range(i+1, n-2) if i+j < n-2}
    deg = [sum(i in edge for edge in host) for i in range(n)]
    slots = [[v for v in range(n) if deg[v] > sum(i in edge for edge in small)]
             for i in range(n-2)]
    shapes = set()

    def embed(p):
        if len(p) < n-2:
            j = len(p)
            for v in slots[j]:
                if v not in p and all((i, j) not in small or p[i]+v < n
                                      for i in range(j)):
                    embed(p + [v])
            return
        gone = {tuple(sorted((p[i], p[j]))) for i, j in small}
        edges = host - gone
        if len(edges) != n-1:
            raise ArithmeticError("edge count")
        seen = {0}
        while True:
            updated = seen | {v for e in edges if seen.intersection(e) for v in e}
            if seen == updated:
                break
            seen = updated
        if len(seen) == n:
            shapes.add(key(n, edges))

    embed([])
    return shapes


def run(stop):
    expected = [None, None, 1, 1, 2, 3, 6, 10, 20, 38, 76, 150, 299, 600, 1199, 2407]
    counts = [None, None, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235, 551, 1301, 3159, 7741]
    for n in range(2, stop+1):
        trees = catalogue(n)
        accepted = set()
        for t in trees:
            w = chain.realize(n, t)
            if w is not None:
                chain.check(n, t, w)
                accepted.add(key(n, t))
        by_embedding = direct(n)
        if not (len(trees) == counts[n] and len(accepted) == expected[n]
                and by_embedding == accepted):
            raise ArithmeticError(f"order {n} mismatch")
        print(n, len(accepted), "of", len(trees), flush=True)

    # A repeated tree label and a reversed residual map must both fail.
    t = [(i, i+1) for i in range(7)]
    f, g = chain.realize(8, t)
    controls = [([f[1]] + f[1:], g), (f, g[::-1])]
    for bad in controls:
        try:
            chain.check(8, t, bad)
        except ValueError:
            continue
        raise ArithmeticError("invalid partition accepted")
    print("Accepted classes agree. Both damaged partitions were rejected.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--through", type=int, default=15, choices=range(2, 16))
    run(ap.parse_args().through)
