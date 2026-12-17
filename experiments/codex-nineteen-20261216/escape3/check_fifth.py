"""Check the injections and order-17 cases in the stream from fifth.cpp."""
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import sys


def need(condition, reason):
    if not condition:
        raise ValueError(reason)


def neighbors(masks):
    return tuple(frozenset(j for j in range(len(masks)) if m >> j & 1)
                 for m in masks)


def tree_code(rows):
    """Try every root, independently of the generator's choice of center."""
    n = len(rows)
    need(sum(map(len, rows)) == 2*(n-1), "tree edge count")
    need(all(i in rows[j] and i != j for i in range(n) for j in rows[i]),
         "tree symmetry")
    reached = {0}
    for _ in range(n):
        reached |= set().union(*(rows[i] for i in reached))
    need(len(reached) == n, "disconnected")

    def word(v, parent):
        return tuple(sorted(word(w, v) for w in rows[v] if w != parent))

    return min(word(v, -1) for v in range(n))


def difference(host, signature, image):
    need(host in (0, 1, 2) and len(image) == 18, "placement")
    above = {(i,j) for j in range(19) for i in range(j) if i+j >= 18}
    if host:
        above.remove((1,18))
        above.add((1,17-host))
    lower = {(i,j) for j in range(12) for i in range(j) if i+j < 17}
    lower |= {(j,17-r) for r,mask in enumerate(signature)
              for j in range(5) if mask >> j & 1}
    need(len(lower) == 72, "lower edge count")
    vertices = {x for edge in lower for x in edge}
    used = {image[x] for x in vertices}
    need(len(used) == len(vertices) and used <= set(range(19)), "injection")
    for i,j in lower:
        above.remove(tuple(sorted((image[i], image[j]))))
    rows = [set() for _ in range(19)]
    for i,j in above:
        rows[i].add(j)
        rows[j].add(i)
    return tree_code(rows)


def cases(tree):
    """Place the low vertices and explicitly assign their neighbors to columns."""
    found = set()
    assigned = set()

    def extend(picked, columns):
        if len(picked) == 5:
            rows = tuple(tree[v] for v in picked)
            if rows in assigned:
                return
            assigned.add(rows)
            for positions in permutations(range(5), len(columns)):
                mapping = dict(zip(columns, positions))
                masks = (0,) + tuple(sum(1 << mapping[x] for x in row)
                                     for row in rows)
                if all(m < (1 << r) for r,m in enumerate(masks)):
                    found.add(masks)
            return
        for v, adjacent in enumerate(tree):
            if v in picked or v in columns or len(adjacent) > len(picked)+1:
                continue
            together = columns | adjacent
            if len(together) <= 5:
                extend(picked+(v,), together)

    extend((), set())
    need(found, "no feasible rows")
    return found


@lru_cache(maxsize=None)
def options(pattern):
    other = tuple((1 << r)-1-m for r,m in enumerate(pattern))
    return {tuple(sorted(a+b for a,b in zip(pattern, p)))
            for p in permutations(other)
            if all(not (a & b) for a,b in zip(pattern, p))}


def main():
    expected = [tuple(map(int, s.split())) for s in Path(sys.argv[1]).read_text().splitlines()]
    need(expected and expected == sorted(set(expected)), "pair list order")
    pairs, large, small, hits = [], {}, {}, {}
    witnesses = 0
    for line in sys.stdin:
        tag, *data = line.split()
        numbers = list(map(int, data))
        if tag == "Q":
            i,j = numbers[:2]
            need(len(numbers) == 38, "tree data")
            pairs.append((i,j))
            code = tree_code(neighbors(numbers[2:21]))
            need(large.setdefault(i, code) == code, "inconsistent spanning shape")
            tree = neighbors(numbers[21:])
            need(small.setdefault(j, tree) == tree, "inconsistent 17-tree")
        else:
            need(tag == "W" and len(numbers) == 26, "witness data")
            i,host = numbers[:2]
            signature = tuple(numbers[2:8])
            need(difference(host, signature, numbers[8:]) == large[i],
                 "wrong spanning tree")
            hits.setdefault(i, set()).add(signature)
            witnesses += 1
    need(pairs == expected, "requests changed")
    accepted = {}
    for j,tree in small.items():
        tree_code(tree)
        accepted[j] = [options(pattern) for pattern in cases(tree)]
    for i,j in pairs:
        need(all(hits[i] & choices for choices in accepted[j]), "missing case")
    print("PASS", len(pairs), "pairs,", witnesses, "injections,",
          sum(map(len, accepted.values())), "order-17 row patterns")


if __name__ == "__main__":
    main()
