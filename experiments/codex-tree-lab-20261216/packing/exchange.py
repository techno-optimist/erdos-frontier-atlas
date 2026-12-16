"""Count possible shortenings and the number of ways back at order 17."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chain import half
from chain_check import catalogue, key


def require(test, message):
    if not test:
        raise ValueError(message)


def hosts():
    """Reversing labels identifies the join inside the two complements."""
    join = half(17) - {(0, 16)}
    join = {(17-b, 17-a) for a,b in join}
    complete = set(combinations(range(18), 2))
    outer = half(18) | {(1, 17)}
    require(join == complete - outer, "wrong complementary host")
    for v in range(2, 18):
        q = join | {(1, v)}
        r = outer - {(1, v)}
        require(q == complete - r, "overlapping halves")
        require(len(q) == 72 and len(r) == 81, "wrong edge count")

    for x, y in ((8, 9), (16, 17)):
        def swap(v):
            return y if v == x else x if v == y else v
        for g in (join, outer):
            require({tuple(sorted((swap(i), swap(j)))) for i,j in g} == g,
                    "failed symmetry")


def capacity():
    """Test all subsets of the host labels, for both path lists."""
    full = (1 << 18)-1
    orders = ((18, 17, 14, 12, 10, 8, 6, 4, 2),
              (16, 15, 13, 11, 9, 7, 5, 3))
    left = half(18)
    right = set(combinations(range(18), 2)) - left
    blocked = 0
    for side, edges in enumerate((left, right)):
        adj = [0]*18
        for i,j in edges:
            adj[i] |= 1 << j
            adj[j] |= 1 << i
        cap = [sum(min(2*s,k-1) for k in orders[side]) for s in range(19)]
        # Count edges induced by U, so all others meet its complement.
        sizes = bytearray(full+1)
        inside = bytearray(full+1)
        for u in range(full+1):
            if u:
                i = (u & -u).bit_length()-1
                rest = u & (u-1)
                sizes[u] = 1 + sizes[rest]
                inside[u] = inside[rest] + sizes[rest & adj[i]]
            slack = cap[18-sizes[u]] - (len(edges)-inside[u])
            if side:
                # Where one edge must be lost, every candidate meets the set.
                require(slack >= 0 or (slack == -1 and not inside[u]),
                        "complement obstruction")
            else:
                require(slack >= 0, "insufficient original capacity")
                if slack == 0:
                    blocked |= full ^ u

    good = {(i,j) for i,j in right if not (blocked & ((1 << i) | (1 << j)))}
    require(good == {(i,j) for i,j in right if i >= 7}, "wrong transfers")
    print("Admissible one-edge transfers", len(good), "of", len(right))

    subdivisions = set()
    for tree in catalogue(9):
        edges = [(v, 9+i) for i,e in enumerate(tree) for v in e]
        subdivisions.add(key(17, edges))
    require(len(subdivisions) == 47, "wrong subdivision count")
    print("Distinct full subdivisions", len(subdivisions))


def count():
    parents = Counter()
    largest = Counter()
    small = catalogue(16)
    for tree in small:
        ways = Counter(key(17, tree + [(v, 16)]) for v in range(16))
        for target, number in ways.items():
            parents[target] += 1
            largest[target] = max(largest[target], number)

    require(len(small) == 19320 and len(parents) == 48629, "wrong census size")
    print("Distinct shortened shapes per 17-tree")
    print(sorted(Counter(parents.values()).items()))
    print("Maximum number of attachment vertices in a single shortening")
    print(sorted(Counter(largest.values()).items()))
    print("At least three attachment choices", sum(m >= 3 for m in largest.values()))


if __name__ == "__main__":
    hosts()
    capacity()
    count()
