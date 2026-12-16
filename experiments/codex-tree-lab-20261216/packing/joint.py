"""Check J16 for a 16-vertex tree and every odd order through 15."""
from argparse import ArgumentParser
from math import prod
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
DEFAULT = HERE.parents[2] / "certificates" / "erdos-743-parity"


def require(ok, message):
    if not ok:
        raise ValueError(message)


class Host:
    def __init__(self, minimum, fields, edges):
        self.adj, self.edges = stream.graph(minimum, fields, edges)


def join():
    # K1 joined to H15. Build the root without using the projection.
    row = [(1 << 16)-2] + [1 + 2*mask for mask in stream.half(15)]
    return Host(16, [str(x) for x in row], 71)


def prefix(source):
    for line in source:
        if line == b"JOINT\n":
            return
        yield line
    raise ValueError("missing JOINT boundary")


def split(root, child, image, masks, rooted, shapes):
    rem = stream.difference(root, child, image)
    tree, _ = stream.graph(16, masks, 15)
    i = stream.tree_shape(tree, 16, rooted, shapes)
    for v, neighbors in enumerate(tree):
        require(not (neighbors & ~rem[v]), "unavailable edge of 16-tree")
        rem[v] ^= neighbors
    j = stream.tree_shape(rem, 15, rooted, shapes)
    return i, j


def verify(source):
    source = iter(source)
    rooted, shapes = stream.catalogue(16)
    blocks, arcs, language = stream.parse(prefix(source), 15, rooted, shapes)
    root = join()
    forward = [0] * len(shapes[16])
    reverse = [0] * len(shapes[15])
    explicit = {}
    current = None
    rectangles = first_count = second_count = draws = 0

    def child(token, full):
        index = stream.number(token)
        require(index < len(blocks) and blocks[index].k == 13,
                "unknown level-13 block")
        if full:
            require(language.accepts(13, (index,)), "incomplete block")
        return index

    def close():
        if current is not None:
            require(rows and mask, "empty rectangle")
            target = forward if first == 16 else reverse
            for i in rows:
                target[i] |= mask

    for line_number, line in enumerate(source, 1):
        fields = line.split()
        try:
            if len(fields) > 2 and fields[0] in (b"H", b"M"):
                close()
                first = stream.number(fields[1])
                require(first in (15, 16), "invalid first order")
                second = 31-first
                current = Host(second, fields[2:], 71-(first-1))
                require(len(current.adj) <= 16, "oversized midpoint")
                shortcut = fields[0] == b"H"
                if shortcut:
                    require(first == 16 and current.adj == stream.half(15),
                            "invalid shortcut")
                mask = language.all[15] if shortcut else 0
                rows = set()
                rectangles += 1
            elif len(fields) == 2 and fields[0] == b"A" and current is not None:
                tree = stream.difference(root, current, fields[1])
                rows.add(stream.tree_shape(tree, first, rooted, shapes))
                first_count += 1
            elif len(fields) == 3 and fields[0] == b"B" and current is not None:
                require(not shortcut, "unexpected second move")
                end = child(fields[1], True)
                tree = stream.difference(current, blocks[end], fields[2])
                mask |= 1 << stream.tree_shape(tree, second, rooted, shapes)
                second_count += 1
            elif len(fields) == 19 and fields[0] == b"D":
                close()
                current = None
                end = child(fields[1], False)
                pair = split(root, blocks[end], fields[2], fields[3:], rooted, shapes)
                explicit.setdefault(pair, set()).add(end)
                draws += 1
            else:
                raise ValueError("invalid joint record")
        except ValueError as error:
            raise ValueError(f"joint line {line_number}, {error}") from error
    close()

    # The star on 15 has a separate reduction to the verified H15.
    # Put its center at the added vertex. Take a leaf off the 16-tree,
    # pack the shortened tree and lower requests, then use the remaining
    # edge at the added vertex to restore that leaf.
    star = (2**15-2,) + (1,)*14
    star_id = stream.tree_shape(star, 15, rooted, shapes)
    holes = column = direct = 0
    for i, bits in enumerate(forward):
        missing = language.all[15] ^ bits
        while missing:
            j = (missing & -missing).bit_length()-1
            missing &= missing-1
            if reverse[j] & (1 << i):
                continue
            if j == star_id:
                column += 1
                continue
            choices = tuple(sorted(explicit.get((i, j), ())))
            if language.accepts(13, choices):
                direct += 1
            else:
                holes += 1
    require(not holes, f"unverified pairs {holes}")
    count = len(shapes[16]) * prod(len(shapes[k]) for k in range(3,16,2))
    print("PASS", len(blocks), "lower blocks,", arcs, "moves")
    print(rectangles, "rectangles,", first_count, "first and",
          second_count, "second placements,", draws, "direct records")
    print(len(forward)*len(reverse), "pairs including", column,
          "via the star reduction and", direct, "via direct splits")
    print(count, "shape sequences in the join")


def controls():
    root = join()
    require(root.adj == tuple(x & 65535 for x in stream.half(17)[:16]),
            "inconsistent root")
    h15 = stream.Block(15, [str(x) for x in stream.half(15)])
    rooted, shapes = stream.catalogue(16)
    star = stream.difference(root, h15, b"123456789ABCDEF")
    require(stream.tree_shape(star,16,rooted,shapes) >= 0,
            "wrong positive control")
    for invalid in [b"123456789ABCDEE", b"123456789ABCDEG", b"12345"]:
        try:
            stream.difference(root, h15, invalid)
        except ValueError:
            continue
        raise AssertionError("accepted a damaged injection")
    # An injection of H13 inside the used star overlaps that star.
    child = stream.Block(13, [str(x) for x in stream.half(13)])
    try:
        split(root, child, b"0123456789ABC", [str(x) for x in star], rooted, shapes)
    except ValueError:
        return
    raise AssertionError("accepted overlapping trees")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--cert", type=Path, default=DEFAULT,
                        help="directory of the order-17 parity certificate")
    cert = parser.parse_args().cert.resolve()
    sys.path.insert(0, str(cert))
    import stream

    controls()
    with TemporaryDirectory() as tmp:
        exe = Path(tmp) / "projection"
        subprocess.run(["c++", "-O3", "-std=c++17", "-I", str(cert),
                        str(HERE / "projection.cpp"), "-o", str(exe)], check=True)
        cmd = [str(exe), str(cert / "hosts15.txt"), str(cert / "extra17.txt"),
               str(cert / "rectangles.txt"), str(cert / "splits.txt"),
               str(HERE / "joint.txt")]
        with subprocess.Popen(cmd, stdout=subprocess.PIPE) as producer:
            try:
                verify(producer.stdout)
            finally:
                producer.stdout.close()
            require(producer.wait() == 0, "producer failed")
