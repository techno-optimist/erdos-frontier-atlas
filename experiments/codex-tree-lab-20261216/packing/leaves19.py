"""Verify the odd half at 19 with a star at 17, given the H_17 theorem."""
from argparse import ArgumentParser
from functools import lru_cache
from hashlib import sha256
from math import prod
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
CERT = HERE.parents[2] / "certificates" / "erdos-743-parity"
sys.path.insert(0, str(CERT))
import stream


def require(ok, why):
    if not ok:
        raise ValueError(why)


class Host:
    def __init__(self, minimum, fields, count):
        self.adj, self.edges = stream.graph(minimum, fields, count)


ROOT = Host(17, [str(x) for x in stream.half(17)], 72)
SMALL = Host(15, [str(x) for x in stream.half(15)], 56)


def prefix(source, parents=None, digest=None):
    at = -1
    for line in source:
        if line == b"LEAVES19\n":
            return
        if digest is not None:
            digest.update(line)
        if parents is not None:
            # Keep every use of the one partial block needed by branches19.
            fields = line.split()
            if fields[0] == b"G":
                at += 1
            elif stream.number(fields[0]) == 20198:
                parents.append((at, fields[1]))
        yield line
    raise ValueError("missing boundary")


def join(adj, a, b):
    adj[a] |= 1 << b
    adj[b] |= 1 << a


def take(adj, text, order, rooted, shapes):
    """Remove a tree word, checking each edge independently."""
    require(len(text) == 17, "bad parent count")
    tree = [0]*17
    roots = occupied = 0
    for i, v in enumerate(text.translate(stream.DECODE)):
        if text[i] == 45:  # dash for a label outside this tree
            continue
        require(v < 17 and text[v] != 45, "invalid parent")
        occupied += 1
        if i == v:
            roots += 1
            continue
        require(adj[i] & (1 << v), "unavailable edge")
        adj[i] ^= 1 << v
        adj[v] ^= 1 << i
        join(tree, i, v)
    require(occupied == order and roots == 1, "wrong number of edges")
    return tree, stream.tree_shape(tree, order, rooted, shapes)


def initial(rooted, shapes, full):
    # A degree-two vertex adjacent to a leaf cannot be the centroid.
    # Accordingly a pendant two-edge path is exactly a rooted branch
    # with two vertices, possibly nested inside another branch.
    path = [False]*len(rooted)
    for subtrees, i in rooted.items():
        path[i] = subtrees == (0,) or any(path[j] for j in subtrees)
    done = [0]*len(shapes[19])
    for branches, i in shapes[19].items():
        if any(path[j] for j in branches):
            done[i] = full
    return done


def extend(tree, zero, rooted, shapes):
    # Both parents may be the same. The second new leaf must attach
    # to an old vertex, so this loops only over the original 17 labels.
    require(len(tree) == 17 and 0 <= zero < 17, "invalid extension")
    extended = list(tree) + [0, 0]
    join(extended, zero, 17)
    rows = set()
    for v in range(17):
        join(extended, v, 18)
        rows.add(stream.tree_shape(extended, 19, rooted, shapes))
        extended[18] = 0
        extended[v] ^= 1 << 18
    return rows


def reverse_tree(middle, word, zero):
    tree = stream.difference(ROOT, middle, word)
    require(word[zero] == ord("0"), "wrong preimage of zero")
    return tree


def verify(source):
    source = iter(source)
    rooted, shapes = stream.catalogue(19)
    counts = [len(s) for s in shapes]
    require(counts[13:20:2] == [1301, 7741, 48629, 317955], "catalogue mismatch")
    parents = []
    digest = sha256()
    blocks, arcs, language = stream.parse(prefix(source, parents, digest), 15, rooted, shapes)
    blocks[0].digest = digest.digest()
    blocks[20198].parents = parents
    full = language.all[15]
    done = initial(rooted, shapes, full)
    easy = done.count(full)
    require(easy == 299089, "unexpected pendant count")
    print("Verified lower blocks", len(blocks), "injections", arcs,
          "pendant shapes", easy, flush=True)

    @lru_cache(maxsize=2048)
    def child(token, k):
        i = stream.number(token)
        require(i < len(blocks) and blocks[i].k == k, "wrong child level")
        require(language.accepts(k, (i,)), "child lacks a continuation")
        return blocks[i]

    mode = None
    products = left = right = splits = lower = 0
    explicit = {}

    def close():
        if mode is None:
            return
        require(rows and columns, "empty factor")
        if mode == b"D":
            for i in rows:
                key = i, blue
                explicit[key] = explicit.get(key, 0) | columns
                if explicit[key] == language.all[13]:
                    done[i] |= 1 << blue
        else:
            for i in rows:
                done[i] |= columns

    for number, line in enumerate(source, 1):
        try:
            fields = line.split()
            tag = fields[0]
            if tag in (b"H", b"F", b"R", b"D", b"END"):
                close()
                if tag == b"END":
                    require(len(fields) == 1 and next(source, None) is None, "trailing data")
                    break
                mode = tag
                rows, columns, zero = set(), 0, 0
                if mode == b"D":
                    require(len(fields) == 3, "bad direct pair")
                    adj = list(ROOT.adj)
                    red, _ = take(adj, fields[1], 17, rooted, shapes)
                    _, blue = take(adj, fields[2], 15, rooted, shapes)
                    rows = extend(red, 0, rooted, shapes)
                    # Keep all labels including isolates in this direct case.
                    class Residual:
                        pass
                    middle = Residual()
                    middle.adj = adj
                    splits += 1
                    continue
                products += 1
                if mode == b"H":
                    require(len(fields) == 1, "extra shortcut fields")
                    middle = SMALL
                    columns = full
                elif mode == b"F":
                    middle = Host(15, fields[1:], 56)
                    require(len(middle.adj) <= 17, "oversize host")
                else:
                    zero = stream.number(fields[1])
                    middle = Host(17, fields[2:], 58)
                    require(len(middle.adj) == 17 and zero < 17, "wrong reverse host")
            elif mode in (b"H", b"F", b"R") and tag == b"A":
                if mode == b"R":
                    require(len(fields) == 3, "bad reverse left")
                    red = stream.difference(middle, child(fields[1], 13), fields[2])
                else:
                    require(len(fields) == 2, "bad forward left")
                    red = stream.difference(ROOT, middle, fields[1])
                stream.tree_shape(red, 17, rooted, shapes)
                rows.update(extend(red, zero, rooted, shapes))
                left += 1
            elif mode in (b"F", b"R") and tag == b"B":
                if mode == b"R":
                    require(len(fields) == 2, "bad reverse right")
                    tree = reverse_tree(middle, fields[1], zero)
                else:
                    require(len(fields) == 3, "bad forward right")
                    tree = stream.difference(middle, child(fields[1], 13), fields[2])
                columns |= 1 << stream.tree_shape(tree, 15, rooted, shapes)
                right += 1
            elif mode == b"D" and tag == b"L":
                require(len(fields) == 3, "bad thirteen-tree placement")
                tree = stream.difference(middle, child(fields[1], 11), fields[2])
                columns |= 1 << stream.tree_shape(tree, 13, rooted, shapes)
                lower += 1
            else:
                raise ValueError("unrecognized record")
        except (IndexError, KeyError, ValueError) as exc:
            raise ValueError(f"record {number} in upper stream: {exc}") from exc
    else:
        raise ValueError("missing END")
    missing = sum(bin(full ^ row).count("1") for row in done)
    require(not missing, f"missing pairs: {missing}")
    print("Products", products, "A", left, "B", right, "D", splits, "L", lower)
    print("PASS", counts[19]*counts[15], "pairs at orders 19 and 15")
    print(prod(counts[2:17])*counts[18]*counts[19], "sequences with the order-17 star")
    return blocks


def run():
    with TemporaryDirectory() as tmp:
        binary = str(Path(tmp) / "leaves19")
        subprocess.run(["c++", "-O3", "-std=c++17", "-I", str(CERT),
                        str(HERE / "leaves19.cpp"), "-o", binary], check=True)
        with subprocess.Popen([binary, str(HERE / "leaves19.txt")], cwd=CERT,
                              stdout=subprocess.PIPE) as proc:
            try:
                blocks = verify(proc.stdout)
            finally:
                proc.stdout.close()
            require(proc.wait() == 0, "generator failed")
    return blocks


def controls():
    """Check the last relabelling directly, including both leaves at zero."""
    def edges(k):
        return {(a, b) for b in range(k) for a in range(b) if a+b < k}

    for old, center in [(list(range(1, 18)), 0), ([0]+list(range(2, 18)), 1)]:
        for v in old:
            used = {(old[a], old[b]) for a, b in edges(17)}
            link = tuple(sorted((center, v)))
            restored = {(0, 18), link}
            star = edges(19) - used - restored
            require(used | restored <= edges(19) and len(star) == 16
                    and all(center in e for e in star), "bad star or restoration")

    def rejects(fn, why):
        try:
            fn()
        except ValueError as exc:
            require(str(exc) == why, "unexpected rejection")
        else:
            raise ValueError(f"accepted malformed input ({why})")

    valid = stream.ALPHABET[:17]
    reverse_tree(ROOT, valid, 0)
    rejects(lambda: reverse_tree(ROOT, valid, 1), "wrong preimage of zero")
    rejects(lambda: stream.difference(ROOT, ROOT, b"0"*17), "invalid injection")
    rejects(lambda: take(list(ROOT.adj), b"0"*16+b"1", 17, {}, {}),
            "unavailable edge")
    rejects(lambda: list(prefix([b"G 0\n"])), "missing boundary")
    print("PASS 34 restorations and four negative controls")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--controls-only", action="store_true")
    options = parser.parse_args()
    controls()
    if not options.controls_only:
        run()
