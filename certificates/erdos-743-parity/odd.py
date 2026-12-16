"""Independent checker for a grouped proof of universality of the odd half."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json
import sys

# Load only the sibling checker, including in isolated Python.
spec = spec_from_file_location("stream", Path(__file__).with_name("stream.py"))
base = module_from_spec(spec)
spec.loader.exec_module(base)


def require(ok, why):
    if not ok:
        raise ValueError(why)


def prefix(source):
    for line in source:
        if line == b"PAIRS\n":
            return
        yield line
    raise ValueError("missing PAIRS boundary")


class Host:
    def __init__(self, minimum, fields, edges):
        self.adj, self.edges = base.graph(minimum, fields, edges)


def verify(source, n=17):
    require(n in (7, 9, 11, 13, 15, 17), "unsupported odd order")
    source = iter(source)
    rooted, shapes = base.catalogue(n)
    blocks, arcs, language = base.parse(prefix(source), n - 2, rooted, shapes)
    root = Host(n, [str(x) for x in base.half(n)], n * n // 4)
    counts = [len(row) for row in shapes]
    # Bit j of forward[i] and bit i of reverse[j] refer to the same pair.
    forward = [0] * counts[n]
    reverse = [0] * counts[n - 2]
    explicit = {}
    current = None
    rectangles = left = right = draws = 0

    def child(token, full):
        v = base.number(token)
        require(v < len(blocks) and blocks[v].k == n - 4, "bad terminal level")
        if full:
            require(language.accepts(n - 4, (v,)), "incomplete terminal block")
        return v

    def close():
        if current is None:
            return
        require(rows and mask, "empty rectangle")
        target = forward if first == n else reverse
        for i in rows:
            target[i] |= mask

    for number, raw in enumerate(source, 1):
        f = raw.split()
        try:
            if len(f) > 2 and f[0] in (b"H", b"M"):
                close()
                first = base.number(f[1])
                require(first in (n, n - 2), "bad first order")
                second = 2 * n - 2 - first
                current = Host(second, f[2:], len(root.edges) - first + 1)
                require(len(current.adj) <= n, "oversized intermediate graph")
                shortcut = f[0] == b"H"
                if shortcut:
                    require(first == n and current.adj == base.half(n - 2),
                            "invalid half-graph shortcut")
                rows = set()
                mask = language.all[n - 2] if shortcut else 0
                rectangles += 1
            elif len(f) == 2 and f[0] == b"A" and current is not None:
                tree = base.difference(root, current, f[1])
                rows.add(base.tree_shape(tree, first, rooted, shapes))
                left += 1
            elif len(f) == 3 and f[0] == b"B" and current is not None:
                require(not shortcut, "second move after shortcut")
                end = child(f[1], True)
                tree = base.difference(current, blocks[end], f[2])
                mask |= 1 << base.tree_shape(tree, second, rooted, shapes)
                right += 1
            elif len(f) == n + 3 and f[0] == b"D":
                close()
                current = None
                end = child(f[1], False)
                rem = list(base.difference(root, blocks[end], f[2]))
                big, _ = base.graph(n, f[3:], n - 1)
                i = base.tree_shape(big, n, rooted, shapes)
                for u, adj in enumerate(big):
                    require(not (adj & ~rem[u]), "overlapping or absent tree edge")
                    rem[u] ^= adj
                j = base.tree_shape(rem, n - 2, rooted, shapes)
                explicit.setdefault((i, j), set()).add(end)
                draws += 1
            else:
                raise ValueError("malformed pair record")
        except ValueError as error:
            raise ValueError(f"pair line {number}: {error}") from error
    close()

    for i, bits in enumerate(forward):
        missing = language.all[n - 2] ^ bits
        while missing:
            j = (missing & -missing).bit_length() - 1
            missing &= missing - 1
            if reverse[j] & (1 << i):
                continue
            choices = tuple(sorted(explicit.get((i, j), ())))
            if not language.accepts(n - 4, choices):
                raise ValueError(f"uncovered pair {i}, {j}")
    return dict(odd=n, tree_counts=counts[2:], blocks=len(blocks), arcs=arcs,
                rectangles=rectangles, first=left, second=right, splits=draws,
                pairs=counts[n] * counts[n - 2], verified=True)


if __name__ == "__main__":
    if len(sys.argv) != 2 or not sys.argv[1].isascii() or not sys.argv[1].isdigit():
        sys.exit("usage: python3 odd.py ORDER < proof")
    try:
        print(json.dumps(verify(sys.stdin.buffer, int(sys.argv[1])),
                         sort_keys=True, separators=(",", ":")))
    except ValueError as error:
        sys.exit(f"REJECT {error}")
