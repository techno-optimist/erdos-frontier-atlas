"""Merge two trees into a star and a smaller tree. Labels start at zero."""
import argparse
from collections import Counter
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chain import vertices
from chain_check import catalogue


def branches(adj, root):
    """Components after deleting root, each starting with the adjacent vertex."""
    out = []
    for v in adj[root]:
        seen, part = {root, v}, [v]
        for u in part:
            for w in adj[u]:
                if w not in seen:
                    seen.add(w)
                    part.append(w)
        out.append(part)
    return sorted(out, key=len, reverse=True)


def identify(n, top, x, m, other, y):
    """Return the image of the order-m tree on the order-n labels, or None."""
    if not 2 <= m < n or x not in range(n) or y not in range(m):
        raise ValueError("bad labels or orders")
    a, b = vertices(n, top), vertices(m, other)
    if (len(a[x]) + len(b[y]) != n-1
            or sum(len(a[v]) == 1 for v in a[x]) < n-1-m):
        return None
    active = branches(a, x)[:m-len(b[y])]
    reached = 1
    free = active[0][1:]
    p = [None]*m
    p[y] = x
    for group in branches(b, y):
        p[group[0]] = free.pop()
        for v in group[1:]:
            part = active[reached]
            reached += 1
            p[v] = part[0]
            free.extend(part[1:])
    if free or reached != len(active) or None in p:
        raise ArithmeticError("incomplete matching")
    return p


def residual(n, top, x, m, other, p):
    """Verify the edge partition and return the surviving m-vertex tree."""
    if len(p) != m or len(set(p)) != m or not set(p) <= set(range(n)):
        raise ValueError("invalid injection")
    edges = {tuple(sorted(e)) for e in top}
    edges.update(tuple(sorted((p[i], p[j]))) for i, j in other)
    if len(edges) != n+m-2:
        raise ValueError("repeated edge")
    leftover = [e for e in edges if x not in e]
    if len(leftover) != m-1:
        raise ValueError("star incomplete")
    names = sorted({v for pair in leftover for v in pair})
    if len(names) != m:
        raise ValueError("wrong residual order")
    vertices(m, [(names.index(u), names.index(v)) for u, v in leftover])
    return leftover


def brute(n, top, m, other):
    """All choices of identified vertices using literal placements."""
    pairs = set()
    d = [len(a) for a in vertices(n, top)]
    e = [len(a) for a in vertices(m, other)]
    for p in permutations(range(n), m):
        for y, x in enumerate(p):
            if (x, y) in pairs or d[x]+e[y] < n-1:
                continue
            try:
                residual(n, top, x, m, other, p)
            except ValueError:
                continue
            pairs.add((x, y))
    return pairs


def small():
    checked = 0
    for n in range(3, 8):
        for top in catalogue(n):
            for m in range(2, n):
                for other in catalogue(m):
                    got = set()
                    for x in range(n):
                        for y in range(m):
                            p = identify(n, top, x, m, other, y)
                            if p is not None:
                                if p[y] != x:
                                    raise ArithmeticError("wrong identified vertex")
                                residual(n, top, x, m, other, p)
                                got.add((x, y))
                    if got != brute(n, top, m, other):
                        raise ArithmeticError("different identified pairs")
                    checked += 1
    print("Orders through 7 verified against all placements.", checked, "pairs of trees.")


def count(n):
    """For m=n-1 only the sets of degrees matter."""
    def classes(k):
        return Counter(frozenset(map(len, vertices(k, t))) for t in catalogue(k))
    top, other = classes(n), classes(n-1)
    return sum(a*b for s, a in top.items() for t, b in other.items()
               if any(n-1-k in t for k in s))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--count", action="store_true", help="also count the order 15/14 pairs")
    if ap.parse_args().count:
        c = count(15)
        if c != 338234:
            raise ArithmeticError("order 15 count")
        print(c, "order 15/14 pairs with complementary degrees.")
    small()
