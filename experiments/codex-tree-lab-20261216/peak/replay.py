"""Reproduce the upper example and test both tree enumerations. Python 3.9+."""
from fractions import Fraction as Q
import json
from typing import NamedTuple


def need(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


class Tree(NamedTuple):
    n: int
    alpha: int
    b: int
    z0: int
    z1: int
    w0: int
    w1: int

    def join(self, u):
        return Tree(
            self.n + u.n,
            self.alpha + u.alpha - self.b * u.b,
            self.b * (1 - u.b),
            self.z0 * (u.z0 + u.z1),
            self.z1 * u.z0,
            self.w0 * (u.z0 + u.z1) + self.z0 * (u.w0 + u.w1),
            self.w1 * u.z0 + self.z1 * u.w0,
        )

    def ratio(self):
        return Q(self.w0 + self.w1, (self.z0 + self.z1) * self.alpha)

    def key(self, m):
        s = m*m
        return (self.n, self.alpha, self.b, s*self.z1//self.z0,
                s*self.w0//self.z0, s*self.w1//self.z1)


SINGLETON = Tree(1, 1, 1, 1, 1, 0, 1)


def example():
    # Two computations. All comparisons use exact integers or fractions.
    tree = SINGLETON
    r, delta, mu, alpha, b = Q(1), Q(1), Q(1, 2), 1, 1
    for t in (2, 1, 3, 9, 6, 11):
        root = SINGLETON
        for _ in range(t):
            root = root.join(tree)
        tree = root
        r, delta = (1+r)**(-t), 1 - t*delta*r/(1+r)
        mu = t*mu + delta*r/(1+r)
        alpha, b = t*alpha+1-b, 1-b
        need((alpha, b) == (tree.alpha, tree.b), 'independence number')
        need(r == Q(tree.z1, tree.z0), 'root odds')
        need(delta == Q(tree.w1, tree.z1)-Q(tree.w0, tree.z0), 'difference')
        need(tree.ratio() == mu/alpha, 'mean')
    need((tree.n, tree.alpha) == (7800, 5413), 'witness size')
    need(Q('0.47330776383246') < tree.ratio() < Q('0.47330776383247'), 'upper')
    return tree


def enumerate_trees(m, compressed):
    # If compressed=False, keep exact internal data for every tree.
    # Equal records are indistinguishable by every subsequent join.
    rows = [[], [SINGLETON]]
    for n in range(2, m+1):
        seen = {}
        for j in range(1, n):
            for t in rows[j]:
                for u in rows[n-j]:
                    tree = t.join(u)
                    key = tree.key(m) if compressed else tree
                    seen.setdefault(key, tree)
        rows.append(list(seen.values()))
    return min(t.ratio() for row in rows for t in row), sum(map(len, rows))


def main():
    tree = example()
    m = 12
    a, exact = enumerate_trees(m, False)
    b, reduced = enumerate_trees(m, True)
    need(a <= b <= a+Q(2, m) and reduced < exact, 'small enumeration')
    print(json.dumps({
        'surface': 'S:triage:993',
        'vertices': tree.n, 'alpha': tree.alpha,
        'strict_ratio_upper': '0.47330776383247',
        'small_enumeration': {'m': m, 'exact_records': exact,
                              'compressed_records': reduced,
                              'A_m': str(a), 'B_m': str(b)}
    }))


if __name__ == '__main__':
    main()
