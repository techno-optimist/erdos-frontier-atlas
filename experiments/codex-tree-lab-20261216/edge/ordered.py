"""Finite checks of ordered.md using the standard library. Python 3.9+."""

from fractions import Fraction as Q
from itertools import product
from math import comb

if not __debug__:
    raise RuntimeError("These controls need assertions. Run without -O.")


class Tree:
    """An explicit finite graph and its two-state partition sums."""

    def __init__(self):
        self.adj = []

    def edge(self, a, b):
        self.adj[a].append(b)
        self.adj[b].append(a)

    def add(self, parent=None):
        x = len(self.adj)
        self.adj.append([])
        if parent is not None:
            self.edge(x, parent)
        return x

    def terminal(self, parent, k):
        # G_k, d=2, j=0, with R_0=P2 in every step.
        root = self.add(parent)
        b = self.add(root)
        if k == 0:
            c = self.add(b)
            self.add(c)
            d = self.add(c)
            z = self.add(d)
            self.add(z)
        else:
            _, z = self.terminal(b, k - 1)
            self.add(self.add(b))
        return root, z

    def component(self, v, b, s, k, signals):
        assert 0 <= b <= 2**s and v >= s
        n0 = len(self.adj)
        center = self.add()

        def layer(active, levels):
            for _ in range(levels):
                active = [self.add(x) for x in active for _ in range(2)]
            return active

        parents = []
        for _ in range(3):
            for i, x in enumerate(layer([self.add(center)], s - 1)):
                for t in (2*i, 2*i + 1):
                    height = v - s + 2 * (t < b)
                    if height == 0:
                        parents.append(x)
                    else:
                        bottom = layer([self.add(x)], height - 1)
                        parents.extend([u for u in bottom for _ in range(2)])
        leaves = 3 * (2**s + 3*b) * 2**(v - s)
        assert len(parents) == leaves
        if signals:
            extra = self.add(parents.pop())
            minus, _ = self.terminal(extra, k)
            self.terminal(extra, k)
        else:
            minus = None
        plus, z = self.terminal(parents.pop(), k)
        for x in parents:
            self.terminal(x, k)
        assert len(self.adj) - n0 == (4*k + 8) * (leaves + int(signals)) - 2
        return center, plus, minus, z

    def orient(self):
        self.order = [0]
        self.parent = {0: None}
        for x in self.order:
            assert len(self.adj[x]) <= 3
            for y in self.adj[x]:
                if y != self.parent[x]:
                    assert y not in self.parent
                    self.parent[y] = x
                    self.order.append(y)
        assert len(self.order) == len(self.adj)

    def weight(self, activity, forced):
        table = {}
        for x in reversed(self.order):
            vacant = int(forced.get(x) != 1)
            occupied = activity * (forced.get(x) != 0)
            for y in self.adj[x]:
                if y != self.parent[x]:
                    a, b = table.pop(y)
                    vacant *= a + b
                    occupied *= a
            table[x] = vacant, occupied
        return sum(table[0])


def main_chain(reverse=False):
    tree = Tree()
    k, s = 8, 2
    heights = [2, 3, 2]
    components = [tree.component(v, b, s, k, True)
                  for b, v in enumerate(heights)]
    for a, b in zip(components, components[1:]):
        if reverse:
            tree.edge(a[1], b[2])
        else:
            tree.edge(a[2], b[1])
    smoothing = tree.component(2, 0, s, k, False)
    first = tree.add()
    last = tree.add(first)
    tree.edge(first, components[0][3])
    tree.edge(last, smoothing[3])
    tree.orient()

    # This finite test uses the nominal odds, without the limiting tuning.
    m = 3 * 2**k - 2
    activity = m*(1+m)**2
    total = tree.weight(activity, {})
    weights = {}
    for signs in product((-1, 1), repeat=len(heights)):
        forced = {comp[0]: (1 - sign * (-1)**v)//2
                  for comp, sign, v in zip(components, signs, heights)}
        weights[signs] = tree.weight(activity, forced)
    assert sum(weights.values()) == total
    forbidden = 0
    for signs, weight in weights.items():
        if tuple(sorted(signs, reverse=not reverse)) == signs:
            assert 23 * total < 100 * weight < 27 * total
        else:
            forbidden += weight
    assert 0 < 200 * forbidden < total
    directed = weights[(1, 1, -1)]
    if reverse:
        assert 100 * directed < 2 * total
    else:
        assert 100 * directed > 23 * total
    print("chain", "reversed" if reverse else "forward", len(tree.adj),
          "vertices, forbidden mass in parts per million",
          10**6 * forbidden // total, "rounded down")


def quantiles(m):
    # Values of an increasing cubic evaluated at equal probability intervals.
    t = [Q(2*i-m, m) for i in range(m+1)]
    return [Q(3, 4) * (3*x - x**3) for x in t]


def rounded(xs, s, b):
    e = Q(3, 2**s)
    f = 1 + b*e
    out = []
    for x, y in zip(xs, xs[1:]):
        a = (y-x)/3
        power = 1
        while power*a < 1:
            power *= 2
        assert 1 <= power*a < 2
        j = (f*power*a-1) // e
        assert 0 <= j <= 2**s
        hat = (1 + j*e) / (power*f)
        assert (1-e)*a <= hat <= a
        out.append(hat)
    return out


def interpolation():
    tests = 0
    xs = quantiles(19)
    for s in range(2, 10):
        total = None
        e = Q(3, 2**s)
        for b in range(2**s // 3 + 1):
            f = 1 + b*e
            hats = rounded(xs, s, b)
            size = f * sum(hats)
            assert (1-e)*f <= size <= f
            assert total is None or size >= total
            total = size
            tests += len(hats)
        assert f < 2 < f+e
    print("rounded amplitudes:", tests)


def curvature():
    m, p, k = 256, 16, 6
    hats = rounded(quantiles(m), 14, 0)
    positions = [-Q(3, 2)*sum(hats)]
    for a in hats:
        positions.append(positions[-1] + 3*a)
    assert positions == [-x for x in reversed(positions)]
    scale = 2**36
    assert all((scale * x).denominator == 1 for x in positions)
    pos = [int(scale*x) for x in positions]
    u = 3 * scale // 2**k
    coeff = [(-1)**i * comb(p, i) for i in range(p+1)]

    def determinant(x):
        # Sum translated uniform densities by inclusion-exclusion.
        # Discard a common positive factor and use integer coordinates.
        g = h = t = 0
        for a in pos:
            if abs(x-a) >= p*u:
                continue
            for i, c in enumerate(coeff):
                v = x - a + (p-2*i)*u
                if v <= 0:
                    break
                b = c*v**(p-3)
                g += b*v*v
                h += (p-1)*b*v
                t += (p-1)*(p-2)*b
        return g*t - h*h

    values = [determinant(i*scale//64) for i in range(-96, 97)]
    assert all(v > 0 if abs(i-96) <= 82 else v < 0 for i, v in enumerate(values))
    print("curvature: 165 positive and 28 negative exact samples")


if __name__ == "__main__":
    main_chain()
    main_chain(True)
    interpolation()
    curvature()
