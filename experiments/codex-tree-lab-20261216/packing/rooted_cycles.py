"""Direct automorphism enumeration for (7) and (8) in rooted-law.md."""

from collections import Counter
from fractions import Fraction
from itertools import permutations
from pathlib import Path
from runpy import run_path


def check(ok):
    if not ok:
        raise ArithmeticError("cycle calculation failed")


def automorphisms(adj, rooted):
    """All permutations in the group. Tree size is at most eight."""
    n = len(adj)
    degrees = [len(adj[i]) for i in range(n)]
    edges = [(i, j) for i in adj for j in adj[i] if i < j]
    fixed = (0,) if rooted else ()
    for tail in permutations(range(len(fixed), n)):
        p = fixed + tail
        if any(d != degrees[p[i]] for i, d in enumerate(degrees)):
            continue
        if all(p[v] in adj[p[u]] for u, v in edges):
            yield p


def collect(data, adj, rooted):
    n = len(adj)
    count = Counter()
    size = 0
    for p in automorphisms(adj, rooted):
        size += 1
        unused = set(range(n))
        while unused:
            v = unused.pop()
            w, r = p[v], 1
            while v != w:
                unused.remove(w)
                w, r = p[w], r + 1
            count[r] += r
    check(size and sum(count.values()) == n*size)
    for r, freq in count.items():
        data[n, r] += Fraction(freq, size)
    return size


def main():
    load = lambda f: run_path(str(Path(__file__).with_name(f)))
    api = load("rooted_orbits.py")
    laws = load("rooted_law.py")
    limit = 8
    y, _ = laws["polya"](limit)
    c = laws["coefficients"](y, limit)
    rooted, free, unrooted = Counter(), Counter(), set()
    groups = permutations_total = 0
    for tree in load("rooted.py")["trees"](limit):
        adj = api["graph"](tree)
        key = min(api["shape"](adj, v) for v in adj)
        size = collect(rooted, adj, True)
        check(size == api["automorphisms"](api["normalize"](tree)))
        permutations_total += size
        groups += 1
        if key not in unrooted:
            unrooted.add(key)
            permutations_total += collect(free, adj, False)
            groups += 1
    for n in range(1, limit + 1):
        for r in range(1, n + 1):
            # Z_r = C_r / (1-z^r)
            check(rooted[n, r] == sum(c[j, r] for j in range(n, 0, -r)))
            # Coefficients of (7)
            root = y[n] if r == 1 else 0
            for d in range(1, r + 1):
                if r % d == 0:
                    root += sum(y[n - d*j] * rooted[j, r // d]
                                for j in range(1, (n-1)//d + 1))
            check(rooted[n, r] == root)
            # Coefficients of (8)
            value = root - sum(y[n-j] * rooted[j, r] for j in range(1, n))
            if r % 2 == 0 and n % 2 == 0:
                value += rooted[n//2, r//2]
            check(free[n, r] == value)
    print("groups", groups, "automorphisms", permutations_total)
    print("rooted n=8", [int(rooted[8, r]) for r in range(1, 9)])
    print("free n=8", [int(free[8, r]) for r in range(1, 9)])


if __name__ == "__main__":
    main()
