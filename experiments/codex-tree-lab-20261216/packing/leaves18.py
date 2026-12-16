"""Verify H_18 for every request if the order-16 tree is a star."""
from math import prod
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
CERT = HERE.parents[2] / "certificates" / "erdos-743-parity"
sys.path.insert(0, str(CERT))
import stream

ROOT = stream.Block(16, [str(x).encode('ascii') for x in stream.half(16)])


def check(ok, message):
    if not ok:
        raise ValueError(message)


def lower(source):
    for line in source:
        if line == b"LEAVES\n":
            return
        yield line
    raise ValueError("missing LEAVES marker")


def join(tree, a, b):
    tree[a] |= 1 << b
    tree[b] |= 1 << a


def path(word):
    # Each of the first 15 entries picks the parent of the next vertex.
    # The last one is the attachment point for the new length-two path.
    check(len(word) == 16, "wrong length")
    tree = [0] * 18
    for j, parent in enumerate(word.translate(stream.DECODE), 1):
        check(parent < j, "invalid parent")
        join(tree, parent, j)
    join(tree, 16, 17)
    return tree


def attach(child, image, v):
    check(child.k == 14 and 0 <= v < 16, "bad child or attachment")
    tree = stream.difference(ROOT, child, image)
    tree.extend([0, 0])
    join(tree, 0, 16)
    join(tree, v, 17)
    return tree


def verify(source):
    rooted, shapes = stream.catalogue(18)
    blocks, arcs, language = stream.parse(lower(source), 16, rooted, shapes)
    # At this point H_16 is certified for arbitrary even requests.
    free = set()
    routes = {}
    for line in source:
        fields = line.split()
        if len(fields) == 2 and fields[0] == b"P":
            tree = path(fields[1])
            free.add(stream.tree_shape(tree, 18, rooted, shapes))
        elif len(fields) == 4 and fields[0] == b"L":
            index = stream.number(fields[1])
            check(0 <= index < len(blocks), "unknown block")
            tree = attach(blocks[index], fields[2], stream.number(fields[3]))
            label = stream.tree_shape(tree, 18, rooted, shapes)
            routes.setdefault(label, set()).add(index)
        else:
            raise ValueError("invalid leaf record")
    for label in range(len(shapes[18])):
        if label not in free:
            reach = tuple(sorted(routes.get(label, ())))
            check(language.accepts(14, reach), f"uncovered shape {label}")
    count = len(shapes[18]) * prod(len(shapes[k]) for k in range(2, 15, 2))
    print("PASS", len(blocks), "blocks,", arcs, "moves")
    print(len(free), "via paths,", len(routes.keys() - free), "via two leaves,",
          sum(map(len, routes.values())), "distinct shape and block pairs")
    print(count, "even sequences with the order-16 star")


def controls():
    for word in [b"0" * 15, b"0" * 15 + b"G", b"1" + b"0" * 15]:
        try:
            path(word)
        except ValueError:
            continue
        raise AssertionError("invalid path accepted")
    fields = [str(x).encode("ascii") for x in stream.half(14)]
    child = stream.Block(14, fields)
    for image, v in [(b"0" * 14, 1), (b"123456789ABCDE", 16)]:
        try:
            attach(child, image, v)
        except ValueError:
            continue
        raise AssertionError("invalid two-leaf record accepted")


if __name__ == "__main__":
    controls()
    with TemporaryDirectory() as tmp:
        exe = Path(tmp) / "leaves18"
        subprocess.run(["c++", "-O3", "-std=c++17", "-I", str(CERT),
                        str(HERE / "leaves18.cpp"), "-o", str(exe)], check=True)
        cmd = [str(exe), str(CERT / "hosts15.txt"), str(CERT / "extra16.txt"),
               str(HERE / "leaves18.txt")]
        with subprocess.Popen(cmd, stdout=subprocess.PIPE) as producer:
            try:
                verify(producer.stdout)
            finally:
                producer.stdout.close()
            check(producer.wait() == 0, "producer failed")
