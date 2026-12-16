"""Small direct checks for rooted-distance.md. Python 3.9+."""
from itertools import combinations


def check(b):
    if not b:
        raise ArithmeticError("distance test failed")


def edge(u, v):
    return min(u, v), max(u, v)


def grow(q):
    """Enumerate root assignments as the two ends of the path are removed."""
    n = 2*q+1

    def peel(left, right, taken, last):
        if right == left + 1:
            yield [left, right], []
            return
        for x, p in ((left, left+1), (right, right-1)):
            for root in range(left, right+1):
                if root in (x, p) or root in taken:
                    continue
                lost = int(x not in taken)
                if lost + last > 1:
                    continue
                for order, roots in peel(left + (x == left), right - (x == right),
                                         taken | {root}, last + lost):
                    yield order + [x], roots + [root]
    found = 0
    for order, roots in peel(0, n-1, {q}, 0):
        if order[1] == q:
            order[0], order[1] = order[1], order[0]
        check(order[0] == q and roots == order[1:-1])
        check(all(abs(order[i]-order[i-2]) == 1 for i in range(2, n)))
        found += 1
    check(found == 2)
    return found


def verify(q):
    # B_0,...,B_q are 0,...,q and C_1,...,C_q are q+1,...,2q.
    n = 2*q+1
    labels = range(n)
    b = list(range(q+1))
    c = [None] + list(range(q+1, n))
    path = c[:0:-1] + b
    arcs = {edge(x, y) for x, y in zip(path, path[1:])}
    order = [b[0]] + [v for i in range(1, q+1) for v in (c[i], b[i])]
    odd, used, roots = set(arcs), set(arcs), {b[0], b[q]}
    for j in range(2, n):
        x = order[j]
        star = {edge(x, v) for v in order[:j]} - arcs
        check(len(star) == j-1 and not (star & used))
        check(edge(x, order[j-1]) in star and order[j-1] not in roots)
        used.update(star)
        roots.add(order[j-1])
        if j % 2:
            odd.update(star)
    check(used == set(combinations(labels, 2)) and roots == set(labels))
    clique = [b[0]] + c[2:]
    independent = [c[1]] + b[1:]
    index = {v: i for i, v in enumerate(clique[::-1] + independent)}
    half = {e for e in used if sum(index[v] for v in e) < n}
    check(odd - half == {edge(b[i-1], b[i]) for i in range(2, q+1)})
    check(half - odd == {edge(c[i], b[i]) for i in range(2, q+1)})
    masks = [(1 << u) | (1 << v) for u, v in odd]
    best = len(odd)
    for cover in combinations(labels, q):
        selected = sum(1 << v for v in cover)
        exposed = sum(not (m & selected) for m in masks)
        best = min(best, exposed)
    check(best == q-1)
    return best


if __name__ == "__main__":
    for q in range(1, 10):
        print("order", 2*q+1, "plays", grow(q), "exchanges", verify(q))
