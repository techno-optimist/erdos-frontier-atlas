"""Check that an entire family of remainders covers every lower request."""
from collections import defaultdict
from pathlib import Path
import importlib.util
import os
import shlex
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
PARITY = HERE.parents[2] / "certificates" / "erdos-743-parity"
PRODUCER = HERE.parent / "destinations" / "frontier_stream.cpp"
ALPHABET = "0123456789ABCDEFGHI"


def branches(*counts):
    return tuple(sorted("(" + "()" * c + ")" for c in counts))


# Read the shapes by their branches from a center. The numbers are just
# mnemonic labels for people using the leaf-extension catalogue.
SHAPES = {
    42087: branches(2, 2, 2, 2, 2, 2),
    76893: branches(3, 3, 3, 3, 1),
    76895: branches(3, 3, 3, 2, 2),
    32756: branches(3, 2, 2, 2, 2, 1),
    1136: branches(1, 1, 1, 1, 1, 1, 1, 1),
    13247: branches(4, 4, 3, 1),
    13249: branches(4, 4, 2, 2),
    13262: branches(4, 3, 3, 2),
    23735: branches(3, 3, 3, 3),
    10741: branches(3, 2, 2, 2, 2),
}
REQUIRED = {
    (76895, 10741), (76895, 23735), (76895, 13262),
    (76893, 1136), (76893, 10741), (76893, 23735),
    (42087, 10741), (42087, 23735), (42087, 13262),
    (42087, 13249), (42087, 13247), (32756, 23735),
}


def remove(host, word, size, target):
    if len(word) != 19 or word.count("-") != 19-size:
        raise ValueError("wrong tree size")
    adj = {i: [] for i, c in enumerate(word) if c != "-"}
    roots = 0
    for i in adj:
        j = ALPHABET.index(word[i])
        if j == i:
            roots += 1
            continue
        if j not in adj or not host[i] >> j & 1:
            raise ValueError("absent parent or edge")
        host[i] ^= 1 << j
        host[j] ^= 1 << i
        adj[i].append(j)
        adj[j].append(i)
    seen = set()

    def rooted(i, parent):
        if i in seen:
            raise ValueError("cycle")
        seen.add(i)
        children = sorted(rooted(j, i) for j in adj[i] if j != parent)
        return "(" + "".join(children) + ")"

    if roots != 1:
        raise ValueError("expected one root")
    for i in adj:
        if len(adj[i]) != len(target):
            continue
        seen.clear()
        seen.add(i)
        parts = sorted(rooted(j, i) for j in adj[i])
        if len(seen) == size and tuple(parts) == target:
            return
    raise ValueError("wrong shape")


def key(graph):
    high = sorted((i for i, mask in enumerate(graph) if bin(mask).count("1") >= 8),
                  key=lambda i: -bin(graph[i]).count("1"))
    if len(high) != 7:
        raise ValueError("expected seven high vertices")
    clique = sum(1 << i for i in high)
    for p, i in enumerate(high):
        if bin(graph[i]).count("1") != 14-p or (graph[i] & clique) != clique ^ (1 << i):
            raise ValueError("wrong clique")
    masks = []
    for i, mask in enumerate(graph):
        if mask and i not in high:
            if mask & ~clique:
                raise ValueError("low edge")
            masks.append(sum(1 << p for p, j in enumerate(high) if mask >> j & 1))
    return tuple(sorted(masks))


def placements(lines):
    for line in lines:
        r, b, red, blue = line.split()
        pair = int(r), int(b)
        if pair not in REQUIRED:
            raise ValueError("unexpected pair")
        host = [sum(1 << j for j in range(19) if i != j and i+j < 19) for i in range(19)]
        remove(host, red, 19, SHAPES[pair[0]])
        remove(host, blue, 17, SHAPES[pair[1]])
        yield pair, key(host)


def read(reader, source, targets, inspect=None, required=REQUIRED):
    rooted, shapes = reader.catalogue(15)
    blocks, arcs, language = reader.parse(source, 15, rooted, shapes)
    tops = [i for i, b in enumerate(blocks) if b.k == 15]
    if len(tops) != len(targets)+2 or blocks[tops[0]].adj != reader.half(15):
        raise ValueError("wrong blocks")
    groups = defaultdict(list)
    for (pair, masks), i in zip(targets, tops[1:-1]):
        if key(blocks[i].adj) != masks:
            raise ValueError(f"wrong residual graph for {pair}")
        groups[pair].append(i)
    if set(groups) != required:
        raise ValueError("missing pair")
    for pair, rows in groups.items():
        gaps = language.all[15]
        for i in rows:
            gaps &= ~blocks[i].safe
        omitted = bin(gaps).count("1")
        if not language.accepts(15, tuple(rows)):
            raise ValueError(f"failed continuation for {pair}")
        if inspect is not None:
            inspect(pair, rows, gaps, blocks, rooted, shapes)
        print(pair, len(rows), "graphs,", omitted, "first shapes need a union")
    print("PASS", len(groups), "pairs,", len(blocks), "blocks,", arcs, "injections")


def main(inspect=None):
    targets = list(placements((HERE / "pairs.txt").read_text().splitlines()))
    spec = importlib.util.spec_from_file_location("odd", PARITY / "stream.py")
    reader = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reader)
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "adaptive"
        compiler = shlex.split(os.environ.get("CXX", "c++"))
        subprocess.run([*compiler, "-std=c++17", "-O3", "-I", PARITY, PRODUCER,
                        "-o", exe], check=True)
        args = [exe, PARITY / "hosts15.txt", PARITY / "extra17.txt", HERE / "steps.txt"]
        with subprocess.Popen(args, stdout=subprocess.PIPE) as process:
            try:
                read(reader, process.stdout, targets, inspect)
            except BaseException:
                process.kill()
                raise
            if process.wait():
                raise RuntimeError("producer failed")


if __name__ == "__main__":
    main()
