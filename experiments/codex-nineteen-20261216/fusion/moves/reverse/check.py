"""Test the shifted lower host on two parities. Requires Python 3.9+."""
from functools import lru_cache
from itertools import combinations
from math import gcd


def require(ok, why):
    if not ok:
        raise ValueError(why)


@lru_cache(None)
def partitions(total, largest=None):
    if not total:
        return [()]
    bound = total if largest is None else min(largest, total)
    return [(v,) + tail for v in range(1, bound+1) for tail in partitions(total-v, v)]


def avoids(values, a):
    s = 0
    for v in values:
        s += v
        if s == a:
            return False
    return True


def choose(values, a):
    if avoids(values, a):
        return values
    j = next(i for i in range(1, len(values)) if sum(values[:i]) == a)
    for x in set(values[:j]):
        for y in set(values[j:]):
            if x != y:
                left, right = list(values[:j]), list(values[j:])
                left.remove(x)
                right.remove(y)
                ordered = tuple(left + [y, x] + right)
                require(avoids(ordered, a), "bad boundary exchange")
                return ordered
    return None


def edge(i, j):
    require(i != j, "loop")
    return min(i, j), max(i, j)


@lru_cache(None)
def half(n):
    return {(i, j) for i, j in combinations(range(n), 2) if i+j < n}


def image(graph, labels):
    require(len(set(labels)) == len(labels), "not injective")
    return {edge(labels[i], labels[j]) for i, j in graph}


def peel(n, composition):
    require(sum(composition) == n-2 and min(composition) > 0, "wrong composition")
    f = list(range(n))
    s, old = 0, 0
    for part in composition:
        s += part
        v = s + (2*s > n-2)
        f[old] = v
        old = v
    require(sorted(f) == list(range(1, n))+[n-1], "wrong lower labels")
    lower = image(half(n-2), [f.index(v) for v in range(1, n-1)])
    require(lower <= half(n), "not a subgraph")
    return half(n)-lower, lower


def shape(graph, n, root, degree, positive):
    adj = [set() for _ in range(n)]
    for i, j in graph:
        adj[i].add(j)
        adj[j].add(i)
    require(len(graph) == n-1 and len(adj[root]) == degree, "wrong tree degrees")
    seen = {root} | adj[root]
    loads = []
    for i in adj[root]:
        new = adj[i] - {root}
        require(not seen & new, "overlapping branches")
        seen |= new
        if new:
            loads.append(len(new))
    require(seen == set(range(n)) and sorted(loads) == sorted(positive), "wrong shape")


def check(n, r, a, b, other, tail):
    d = n-r-a
    first, odd = peel(n+1, (r, a+b) + other)
    shape(first, n+1, 0, r+1, (a+b,) + other)
    tree, lower = peel(n, (d-1,) + tail)
    shape(tree, n, 0, d, tail)
    x = n-r
    ax, az = [{j for j in range(n) if v != j and edge(v, j) in lower} for v in (x, 0)]
    extra = set(range(r, r+a))
    if n == 2*(r+a):
        extra.remove(r+a-1)
        extra.add(r+a)
    require(ax == set(range(1, r)) and az == ax | extra, "wrong difference")
    new = list(range(n))
    new[x], new[0] = new[0], new[x]
    shifted = image(lower, new)
    reverse = list(range(n, 0, -1))
    fixed, moved = image(tree, reverse), image(shifted, reverse)
    require(not (fixed & moved or fixed & odd or moved & odd), "collision")
    rest = set(combinations(range(n+1), 2)) - fixed - moved - odd
    require(first-rest == {edge(r, n-j) for j in extra}, "wrong edges lost")
    require(rest-first == {edge(n, n-j) for j in extra}, "wrong edges gained")
    shape(rest, n+1, 0, r+1, (a, b) + other)


def replay(n):
    count = 0
    radial = []
    for r in range(2, n//2):
        for a in range(1, n//2-r+1):
            total = r+a-1
            orders = []
            for row in partitions(total):
                p = choose(row, a)
                bad = len(set(row)) == 1 and a % row[0] == 0
                require((p is None) == bad, "wrong excluded partition")
                if p is not None:
                    orders.append(p)
            g = gcd(a, r-1)
            require(len(orders) == len(partitions(total)) -
                    sum(g % j == 0 for j in range(1, g+1)), "wrong divisor count")
            for c in range(r):
                b = n-1-r-a-c
                for other in partitions(c):
                    for tail in orders:
                        check(n, r, a, b, other, tail)
                    count += len(orders)
                    if len(other) == r-1 and a >= 2:
                        radial.append(("".join(format(v, "X") for v in (b, a)+other),
                                       len(orders)))
    return count, radial


if __name__ == "__main__":
    for size in range(6, 21):
        cases, table = replay(size)
        print(f"Spanning order {size+1}, {cases} checks")
        if size in (18, 19):
            require(len(table) == 21 and len({t for t, _ in table}) == 21,
                    "wrong radial count")
            print("Radial rows", " ".join(f"{s}({c})" for s, c in table))
            print("Radial pairs", sum(c for _, c in table))
