"""Find the forbidden trees needing a direct check at t=15."""
from collections import Counter
from math import factorial
from pathlib import Path
from runpy import run_path


method = run_path(str(Path(__file__).with_name('centroid.py')))
graph = method['graph']
trees = method['trees']
parts = method['parts']
sums = method['sums']
bipartitions = method['bipartitions']
independent = method['independent']


def count_orders(adj):
    """Sum increasing orders over root choices modulo automorphisms."""
    def visit(v, parent):
        children = [visit(w, v) for w in adj[v] if w != parent]
        size = 1+sum(t for _, t, _ in children)
        divisor = size
        for _, _, d in children:
            divisor *= d
        shape = tuple(sorted(x for x, _, _ in children))
        for n in Counter(shape).values():
            divisor *= factorial(n)
        return shape, size, divisor

    rooted = {visit(i, -1) for i in range(len(adj))}
    return sum(factorial(n)//d for _, n, d in rooted)


def main():
    profiles = {p: sums(p) for p in parts(14) if 2*p[-1] <= 16}
    exceptional = []
    for parent in trees(14).values():
        adj = graph(15, ((i, j) for i, j in enumerate(parent) if i))
        capacities = bipartitions(adj)
        for sizes, totals in profiles.items():
            if capacities & totals:
                continue
            if independent(adj, (1,)+sizes):
                continue
            if sizes != (7, 7):
                raise ArithmeticError('unexpected sizes')
            exceptional.append((parent, count_orders(adj)))
    if len(exceptional) != 12:
        raise ArithmeticError('wrong count')
    for parent, expected in exceptional:
        print(*parent[1:], expected)


if __name__ == '__main__':
    main()
