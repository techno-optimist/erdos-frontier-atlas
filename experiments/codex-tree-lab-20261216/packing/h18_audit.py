"""Small independent structural checks for the order-18 parity witnesses.

Run with Python 3.9+ beside complete.md, or give --directory PATH.
This checks the row counts and the actual D and C partitions. It does
not verify suffix universality, rectangle injections, any third-tree
injections or final coverage. Use verify.py --through-18 for those.
"""
from argparse import ArgumentParser
from collections import Counter
from itertools import chain
from math import prod
from pathlib import Path


FILES = {
    # X plus Y rows, D rows, C rows, distinct C pairs
    "crossing.txt": (48775, 0, 0, 0),
    "continued.txt": (70900, 0, 0, 0),
    "deeper.txt": (34048, 68621, 557, 72),
    "harder.txt": (1734, 8799, 1424, 142),
    "islands.txt": (0, 0, 6446, 110),
}
ALPHABET = "abcdefghijklmnopqrstuvwxyz."
DIGITS = {c: (i//9, i//3 % 3, i % 3) for i, c in enumerate(ALPHABET)}
DIGITS["_"] = DIGITS["."]
EDGES = [(i, j) for i in range(1, 18) for j in range(i) if i+j < 18]


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def catalogue():
    """The two independent counting identities in catalogue.md."""
    rooted, free = [0, 1], [0, 1]
    for n in range(2, 19):
        a = sum(rooted[n-j]*sum(m*rooted[m] for m in range(1, j+1) if j % m == 0)
                for j in range(1, n))
        check(a % (n-1) == 0, "nonintegral rooted count")
        rooted.append(a//(n-1))
        b = sum(rooted[j]*rooted[n-j] for j in range(1, n))
        if n % 2 == 0:
            b -= rooted[n//2]
        check(b % 2 == 0, "nonintegral dissymmetry correction")
        free.append(rooted[n]-b//2)
    check(free[14::2] == [3159, 19320, 123867], "even inventory")
    check(prod(free[2:]) == 21753456639622238472421409729590190400,
          "shape sequences")
    print("PASS", prod(free[2:]), "sequences,", prod(free[2:])//free[16],
          "with the order-16 star")


def fingerprint(g):
    """Names of the seven clique vertices are their distinct degrees."""
    order = sorted((i for i, row in enumerate(g) if row), key=lambda v: -len(g[v]))
    top = order[:7]
    check([len(g[i]) for i in top] == [13, 12, 11, 10, 9, 8, 7], "high degrees")
    clique = set(top)
    check(all(set(g[i]) & clique == clique-{i} for i in top), "clique")
    check(all(set(g[i]) <= clique for i in order[7:]), "independent set")
    return tuple(sorted(tuple(sorted(len(g[j]) for j in g[i])) for i in order[7:]))


def bank(folder):
    # Start with H14, and read all 919 additional raw level-14 graphs.
    keys = {fingerprint([[j for j in range(14) if i != j and i+j < 14]
                         for i in range(14)])}
    with (folder / "destinations.txt").open(encoding="ascii") as source:
        for line in source:
            if not line.startswith("14 "):
                continue
            masks = list(map(int, line.partition(":")[0].split()[2:]))
            n = len(masks)
            for i, row in enumerate(masks):
                check(0 < row < 1 << n and not row & (1 << i), "neighbor mask")
                for j in range(i):
                    check((row >> j) & 1 == (masks[j] >> i) & 1, "symmetry")
            g = [[j for j in range(n) if row & (1 << j)] for row in masks]
            check(sum(map(len, g)) == 98, "49-edge graph")
            key = fingerprint(g)
            check(key not in keys, "duplicate destination")
            keys.add(key)
    check(len(keys) == 920, "raw inventory")
    twins = sum(any(len(row) == 7 for row in key) for key in keys)
    check(twins == 198, "true twins")
    print("PASS", len(keys), "destination fingerprints,", twins, "with twins")
    return keys


def tree(g, k, name):
    """Identify by the least parenthesis word over every possible root."""
    live = [i for i, row in enumerate(g) if row]
    check(len(live) == k and sum(map(len, g)) == 2*(k-1), "tree size")
    seen = {live[0]}
    queue = [live[0]]
    for v in queue:
        for w in g[v]:
            if w not in seen:
                seen.add(w)
                queue.append(w)
    check(len(seen) == k, "disconnected tree")

    def rooted(v, parent):
        return "(" + "".join(sorted(rooted(u, v) for u in g[v] if u != parent)) + ")"

    if name:
        return min(rooted(v, -1) for v in live)
    return None


def scan(folder, filename, keys):
    groups, counts = Counter(), Counter()
    with (folder / filename).open(encoding="ascii") as source:
        for line in source:
            if not line.strip() or line.startswith("#"):
                continue
            tag, word, *suffix = line.split()
            check(tag in ("X", "Y", "D", "C"), "route tag")
            counts[tag] += 1
            if tag in ("X", "Y"):
                continue
            if len(word) == 29 and word[9] == word[19] == "+":
                word = word[:9] + word[10:19] + word[20:]
            check(len(word) == 27, "partition length")
            colors = chain.from_iterable(DIGITS[c] for c in word)
            g = [[[] for _ in range(18)] for _ in range(3)]
            for color, (i, j) in zip(colors, EDGES):
                g[color][i].append(j)
                g[color][j].append(i)
            pair = tree(g[1], 18, tag == "C"), tree(g[2], 16, tag == "C")
            if tag == "C":
                check(suffix and all(0 <= int(i) < 4432 for i in suffix),
                      "third-graph index")
                groups[pair] += 1
            else:
                check(not suffix and fingerprint(g[0]) in keys, "direct destination")
    observed = counts["X"]+counts["Y"], counts["D"], counts["C"], len(groups)
    check(observed == FILES[filename], (filename, observed))
    print("PASS", filename, *observed)
    return groups


def audit(folder):
    catalogue()
    check(len(EDGES) == 81, "host size")
    keys, groups = bank(folder), Counter()
    for filename in FILES:
        groups.update(scan(folder, filename, keys))
    check(len(groups) == 324 and sum(groups.values()) == 8427, "conditional groups")
    print("PASS", len(groups), "distinct conditional pairs,", sum(groups.values()),
          "conditional partitions")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, default=Path(__file__).resolve().parent)
    audit(parser.parse_args().directory)
