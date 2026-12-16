"""Recount the red positions for the worked pair in complete.md. Python 3.9+."""
from collections import Counter
from itertools import permutations
from math import comb
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
RED = (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 11, 11, 11, 12, 12)
BLUE = (0, 0, 0, 1, 1, 2, 3, 4, 6, 7, 8, 9, 9, 10, 10)


def positions(parents):
    """Name internal vertices and regard sibling leaves as interchangeable."""
    n = len(parents) + 1
    edges = tuple(enumerate(parents, 1))
    degrees = Counter(u for e in edges for u in e)
    core = [v for v in range(n) if degrees[v] > 1]
    inner = [(i, j) for i, j in edges if i in core and j in core]
    demand = {i: degrees[i] - sum(i in e for e in inner) for i in core}
    choices = 0
    for labels in permutations(range(n), len(core)):
        place = dict(zip(core, labels))
        if any(place[i] + place[j] >= n for i, j in inner):
            continue
        # Leaf neighborhoods are nested. Fill the most restricted first.
        # Every previously assigned leaf is also eligible at the next site.
        left = sorted(core, key=place.get, reverse=True)
        ways, used = 1, 0
        for i in left:
            limit = n - place[i]
            available = limit - sum(u < limit for u in labels) - used
            if available < demand[i]:
                ways = 0
                break
            ways *= comb(available, demand[i])
            used += demand[i]
        choices += ways
    return choices


def main():
    words = runpy.run_path(str(HERE / "union_check.py"))
    tree = words["tree_word"]
    target = tuple(tree(set(enumerate(p, 1)), len(p)+1) for p in (RED, BLUE))
    groups = Counter()
    for path in ("deeper.txt", "harder.txt", "islands.txt"):
        with (HERE / path).open(encoding="ascii") as source:
            for line in source:
                if line.startswith("C "):
                    pair, _ = words["decode"](line.split()[1])
                    groups[pair] += 1
    counts = positions(RED), groups[target], len(groups), sum(groups.values())
    if counts != (2068401, 276, 324, 8427):
        raise ValueError(counts)
    print("PASS", *counts)


if __name__ == "__main__":
    main()
