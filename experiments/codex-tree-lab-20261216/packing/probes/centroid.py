"""A prescribed-root sufficient condition through t=14, including exceptions
to the independent-component method. Uses the tree generator in order_check.py.
"""
from itertools import combinations, combinations_with_replacement
from math import gcd
from pathlib import Path
from runpy import run_path


ops = run_path(str(Path(__file__).with_name('order_check.py')))
graph, trees, parts, code = (ops[name] for name in
                             ('graph', 'trees', 'partitions', 'code'))


def sums(sizes):
    possible = {0}
    for s in sizes:
        possible.update({x+s for x in possible})
    return possible


def bipartitions(adj):
    """All color capacities attainable after deleting a single rank."""
    def sizes(v, parent):
        a, b = 1, 0
        for u in adj[v]:
            if u != parent:
                x, y = sizes(u, v)
                a, b = a+y, b+x
        return a, b

    out = set()
    for v, row in enumerate(adj):
        possible = {0}
        for u in row:
            pair = sizes(u, v)
            possible = {x+y for x in possible for y in pair}
        out.update(possible)
    return out


def independent(adj, capacities):
    """Exhaust all proper colorings with the prescribed class sizes."""
    order = sorted(range(len(adj)), key=lambda x: -len(adj[x]))
    groups = [set() for _ in capacities]

    def assign(i):
        if i == len(adj):
            return True
        v = order[i]
        for group, size in zip(groups, capacities):
            if len(group) < size and group.isdisjoint(adj[v]):
                group.add(v)
                if assign(i+1):
                    return True
                group.remove(v)
        return False

    return assign(0)


def increasing_orders(adj):
    """Give the root the largest label. Assign remaining labels downward
    to any exposed child subtree, remembering its already assigned parent.
    """
    t = len(adj)
    p = [None]*(t-1)

    def visit(i, available):
        if i < 0:
            yield tuple(p)
            return
        for rank, shape in sorted(set(available)):
            p[i] = rank
            later = available.copy()
            later.remove((rank, shape))
            later.extend((i, child) for child in shape)
            yield from visit(i-1, later)

    for root in sorted({code(adj, i) for i in range(t)}):
        yield from visit(t-2, [(t-1, child) for child in root])


def masks(orders):
    """Bit k of allowed[i,j] means the kth word does not forbid edge i,j."""
    blocked = {(i, j): bytearray((len(orders)+7)//8)
               for i in range(12) for j in range(i+1, 13)}
    for k, p in enumerate(orders):
        for i, j in enumerate(p):
            blocked[i, j][k//8] |= 1 << (k % 8)
    full = (1 << len(orders))-1
    return full, {e: full ^ int.from_bytes(bits, 'little')
                  for e, bits in blocked.items()}


def resolve(adj):
    orders = list(increasing_orders(adj))
    if len(orders) != len(set(orders)):
        raise ArithmeticError('repeated order')
    full, allowed = masks(orders)
    branches = list(trees(5, True).values())  # all rooted six-vertex trees
    pending = {pair: full for pair in
               combinations_with_replacement(range(len(branches)), 2)}

    def hits(labels):
        result = []
        for p in branches:
            good = full
            for i in range(1, 6):
                # The six labels decrease from the local root.
                good &= allowed[labels[-1-i], labels[-1-p[i]]]
            result.append(good)
        return result

    # Partition the nonroot ranks as 6 + 6 + 1. The singleton attaches
    # directly to the fresh root. The stride just changes the search order.
    labels = set(range(13))
    cuts = [(a, b) for a in combinations(range(13), 6)
            for b in combinations(sorted(labels-set(a)), 6)]
    if gcd(37, len(cuts)) != 1:
        raise ArithmeticError('bad stride')
    for step in range(len(cuts)):
        a, b = cuts[(37*step) % len(cuts)]
        left, right = hits(a), hits(b)
        for i, j in list(pending):
            pending[i, j] &= ~(left[i] & right[j])
            if not pending[i, j]:
                del pending[i, j]
        if not pending:
            return len(orders), len(branches), step+1
    raise ArithmeticError(('unresolved orders', len(pending)))


def main():
    failures = []
    cases = fallback = 0
    for t in range(1, 15):
        profiles = {p: sums(p) for p in parts(t-1)
                    if not p or 2*p[-1] <= t+1}
        for parent in trees(t-1).values():
            adj = graph(t, ((i, j) for i, j in enumerate(parent) if i))
            capacities = bipartitions(adj)
            for sizes, totals in profiles.items():
                cases += 1
                if capacities & totals:
                    continue
                fallback += 1
                if independent(adj, (1,)+sizes):
                    continue
                if (t, sizes) != (13, (6, 6)):
                    raise ArithmeticError('unexpected case')
                failures.append(adj)
    print('tree and size pairs', cases, 'color searches', fallback,
          'exceptions', len(failures), flush=True)
    if len(failures) != 2:
        raise ArithmeticError('wrong exceptions')
    for adj in failures:
        print('orders, rooted branches, cuts used', resolve(adj), flush=True)


if __name__ == '__main__':
    main()
