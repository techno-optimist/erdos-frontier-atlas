"""Check the order-19 near-star extension in shift19.md, given the earlier proofs."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from math import prod
from pathlib import Path
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
CERT = HERE.parents[2] / "certificates" / "erdos-743-parity"
sys.path.insert(0, str(CERT))
import stream


def require(condition, message):
    if not condition:
        raise ValueError(message)


def edge(u, v):
    require(u != v, "loop")
    return min(u, v), max(u, v)


def half(k):
    return {(i, j) for i, j in combinations(range(k), 2) if i+j < k}


def star(center, leaves):
    return {edge(center, v) for v in leaves}


def image(edges, labels):
    return {edge(labels[i], labels[j]) for i, j in edges}


def masks(edges, size):
    out = [0]*size
    for i, j in edges:
        out[i] |= 1 << j
        out[j] |= 1 << i
    return out


def near(center, leaves, link):
    require(len(leaves) == 15 and len(leaves.intersection(link)) == 1
            and center not in link, "invalid near-star")
    return star(center, leaves) | {link}


def subtract(host, piece):
    require(piece <= host, "edge unavailable")
    return host - piece


def check_half(edges, k):
    # Remove a universal vertex and its pendant neighbor. Isolates
    # are discarded only by the check on the next active vertex count.
    while k >= 2:
        degrees = Counter(v for e in edges for v in e)
        require(len(degrees) == k and max(degrees.values()) == k-1
                and min(degrees.values()) == 1, "expected half-complete graph")
        u = max(degrees, key=degrees.get)
        edges = {e for e in edges if u not in e}
        k -= 2
    require(not edges, "extra edge")


# H17 is embedded on the original labels 0 through 16. A and B are new.
A, B = 17, 18
OLD = set(range(17))
OUT = set(combinations(range(19), 2)) - half(17)
R = subtract(OUT, {edge(16, A), edge(A, B)})


def restorations():
    # Two separate leaves, first at 0. A second parent at 16 is
    # unnecessary in the case without a pendant two-edge path.
    for q in range(16):
        used = {edge(0, A), edge(q, B)}
        if q == 1:
            tree = near(A, set(range(1, 15)) | {B}, edge(B, 0))
        else:
            tree = near(B, set(range(16)) - {q}, edge(1, A))
        check_half(subtract(subtract(OUT, used), tree), 18)

    # A two-edge pendant path at an original label other than 16.
    for w in range(16):
        used = {edge(w, A), edge(A, B)}
        if w == 0:
            tree = near(B, set(range(15)), edge(1, A))
        else:
            tree = near(A, set(range(16)) - {w}, edge(0, B))
        check_half(subtract(subtract(OUT, used), tree), 18)


def digit(c):
    v = stream.DECODE[c]
    require(v < 18, "bad label")
    return v


def host(mode):
    if mode == b"X":
        return half(18)
    require(len(mode) == 2, "bad mode")
    p = digit(mode[1])
    require(2 <= p <= 16, "bad retained edge")
    if mode[:1] == b"a":
        tree = near(A, set(range(16)) - {17-p}, edge(0, B))
        where = [16, B, *range(15, 0, -1), A]
    else:
        q = digit(mode[0])
        require(q < p and q != 1, "bad pair of retained edges")
        tree = near(B, OLD - {17-p, 16 if q == 0 else 17-q}, edge(0, A))
        where = [16, A, *range(15, 0, -1), B]
    leftover = subtract(R, tree)
    require({v for e in leftover for v in e} == set(where), "wrong support")
    return image(leftover, {v: i for i, v in enumerate(where)})


def direct(fields):
    require(len(fields) == 6, "bad direct record")
    c, mask, u, v = map(stream.number, fields[1:5])
    require(c < 19 and mask < 1 << 19, "bad near-star labels")
    tree = near(c, {i for i in range(19) if mask >> i & 1}, edge(u, v))
    labels = fields[5].translate(stream.DECODE)
    require(len(labels) == len(set(labels)) == 16 and max(labels) < 19,
            "bad H16 injection")
    return subtract(subtract(R, tree), image(half(16), labels))


def first(mode, word):
    require(len(word) == 18 and word[0] == ord("0"), "bad tree word")
    tree = {edge(i, digit(word[i])) for i in range(1, 18)}
    require(len(tree) == 17, "repeated edge")
    if mode == b"X":
        degrees = Counter(v for e in tree for v in e)
        require(any(a >= 2 and min(degrees[a], degrees[b]) == 1 for a, b in tree),
                "no movable leaf")
    return tree, subtract(host(mode), tree)


def brooms(rooted, shapes):
    # Two distinct leaf parents. A path between them and all remaining
    # vertices leaves at the ends. Reversal exchanges the leaf counts.
    inventory = {}
    for a in range(1, 9):
        for b in range(a, 17-a):
            k = 18-a-b
            t = {edge(i, i+1) for i in range(k-1)}
            t |= star(0, range(k, k+a)) | star(k-1, range(k+a, 18))
            i = stream.tree_shape(masks(t, 18), 18, rooted, shapes)
            require(i not in inventory, "repeated broom")
            inventory[i] = (a, b)
    require(len(inventory) == 64, "incomplete broom inventory")
    return inventory


def check(source, graphs):
    rooted, shapes = stream.catalogue(19)
    inventory = brooms(rooted, shapes)
    full = (1 << len(shapes[16])) - 1
    special = stream.tree_shape(masks(star(0, range(1, 16)), 16), 16, rooted, shapes)
    lower = [stream.Block(14, list(map(str, g))) for g in graphs]
    done = {i: 0 for i in inventory}
    direct_rows = set()
    modes = Counter()
    source = iter(source)
    middle = None
    last_pair = None
    for line_no, line in enumerate(source, 1):
        try:
            fields = line.split()
            mode = fields[0]
            if mode == b"END":
                require(len(fields) == 1 and next(source, None) is None, "trailing data")
                break
            if mode == b"S":
                require(middle is not None and len(fields) == 3, "orphan injection")
                child = lower[stream.number(fields[1])]
                tree = stream.difference(middle, child, fields[2])
                j = stream.tree_shape(tree, 16, rooted, shapes)
                require(not (done[i] >> j) & 1, "redundant pair")
                done[i] |= 1 << j
                last_pair = i, j
                modes["S"] += 1
                continue
            if mode == b"H":
                adj = masks(direct(fields), 19)
                i = stream.tree_shape(adj, 18, rooted, shapes)
                require(i in done and not done[i], "invalid direct shape")
                direct_rows.add(i)
                done[i] = full
                middle = None
                modes["H"] += 1
                continue

            require(len(fields) == 2, "invalid placement")
            tree, residual = first(mode, fields[1])
            i = stream.tree_shape(masks(tree, 18), 18, rooted, shapes)
            require(i in done and i not in direct_rows, "unexpected shape")
            require(min(inventory[i]) >= 3, "unjustified star shortcut")
            done[i] |= 1 << special
            require(len(residual) == 64, "wrong residual size")
            middle = SimpleNamespace(adj=masks(residual, 18))
            modes["X" if mode == b"X" else "changed"] += 1
        except (IndexError, ValueError, KeyError, StopIteration) as exc:
            raise ValueError(f"record {line_no}: {exc}") from exc
    else:
        raise ValueError("missing END")

    def coverage():
        require(all(row == full for row in done.values()), "missing pairs")

    coverage()
    require(last_pair is not None, "missing explicit part")
    i, j = last_pair
    done[i] ^= 1 << j
    reject(coverage, "missing pairs")
    done[i] ^= 1 << j
    coverage()
    print("Records", dict(modes))
    print("PASS", len(done)*len(shapes[16]), "pairs of a two-parent tree and a 16-tree")
    print("PASS missing-pair control")
    print(prod(map(len, shapes[2:17]))*len(shapes[18])*len(shapes[19]),
          "sequences with the order-17 near-star")


def reject(action, message):
    try:
        action()
    except ValueError as exc:
        require(str(exc) == message, "unexpected rejection")
    else:
        raise ValueError(f"accepted violation: {message}")


def controls():
    restorations()
    for p in range(2, 17):
        host(b"a" + stream.ALPHABET[p:p+1])
        for q in range(p):
            if q != 1:
                host(bytes((stream.ALPHABET[q], stream.ALPHABET[p])))
    reject(lambda: first(b"X", b"0"*18), "no movable leaf")
    reject(lambda: host(b"11"), "bad retained edge")
    reject(lambda: host(b"33"), "bad pair of retained edges")
    reject(lambda: check_half(half(18)-{(0, 1)}, 18), "expected half-complete graph")
    print("PASS 32 restorations, 135 changed hosts and four negative controls", flush=True)


def replay():
    # This stops at the H16 inventory and its lower moves. The main
    # order-18 and order-19 star proofs are separate prerequisites.
    graphs = runpy.run_path(str(HERE / "destinations.py"))["verified"]()
    with TemporaryDirectory() as tmp:
        exe = Path(tmp) / "shift"
        bank = Path(tmp) / "bank.txt"
        with bank.open("w", encoding="ascii") as file:
            for g in graphs:
                print(*g, file=file)
        subprocess.run(["c++", "-std=c++17", "-O3", "-I", str(CERT),
                        str(HERE / "shift19.cpp"), "-o", str(exe)], check=True)
        with subprocess.Popen([str(exe), str(bank), str(HERE / "shift19.txt")],
                              stdout=subprocess.PIPE) as proc:
            try:
                check(proc.stdout, graphs)
            finally:
                proc.stdout.close()
            require(proc.wait() == 0, "witness generator failed")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--controls-only", action="store_true")
    args = parser.parse_args()
    controls()
    if not args.controls_only:
        replay()
