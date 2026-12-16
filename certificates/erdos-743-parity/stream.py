#!/usr/bin/env python3
"""Check a half-graph tree-packing proof on stdin, using only Python's standard library."""

from functools import lru_cache
from itertools import combinations_with_replacement
import sys


MAX_ORDER = 18
MAX_LABELS = 25
ALPHABET = b"0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
DECODE = bytes(ALPHABET.find(bytes([i])) % 256 for i in range(256))


def catalogue(limit):
    """Generate each free tree once by splitting at its centroid(s)."""
    # A rooted tree is an unordered multiset of rooted branches. Integer IDs
    # are consecutive in order of size. The empty tuple is the one-vertex tree.
    rooted = {}
    weights = []

    def forests(total, cap, start=0):
        if not total:
            yield ()
            return
        for i in range(start, len(weights)):
            w = weights[i]
            if w > total or w > cap:
                break
            for tail in forests(total - w, cap, i):
                yield (i,) + tail

    for size in range(1, limit // 2 + 1):
        for key in forests(size - 1, size - 1):
            rooted[key] = len(weights)
            weights.append(size)

    # A unique centroid has every branch strictly smaller than half the
    # tree. Two centroids split it into equal halves, marked here with -1.
    shapes = [{}, {}]
    for k in range(2, limit + 1):
        row = {t: i for i, t in enumerate(forests(k - 1, (k - 1) // 2))}
        if k % 2 == 0:
            halves = (i for i, w in enumerate(weights) if 2 * w == k)
            for a, b in combinations_with_replacement(halves, 2):
                row[(-1, a, b)] = len(row)
        shapes.append(row)
    return rooted, shapes


def tree_shape(adj, k, rooted, shapes):
    """Recognize a k-tree in the difference graph, ignoring isolated labels."""
    # Both blocks have checked edge counts and every child edge was removed
    # once. A component reaching k vertices uses all k-1 remaining edges.
    start = next(i for i, mask in enumerate(adj) if mask)
    parent = [-1] * len(adj)
    parent[start] = start
    order = [start]
    for u in order:
        neighbors = adj[u]
        while neighbors:
            v = (neighbors & -neighbors).bit_length() - 1
            neighbors &= neighbors - 1
            if parent[v] == -1:
                parent[v] = u
                order.append(v)
    if len(order) != k:
        raise ValueError("edge difference is not a tree of the required order")

    # In reverse traversal, stop at the first subtree at least half as
    # large as the tree. All its child subtrees are strictly smaller.
    sizes = [1] * len(adj)
    for v in reversed(order):
        if 2 * sizes[v] >= k:
            break
        sizes[parent[v]] += sizes[v]

    def branches(u, previous):
        neighbors = adj[u] & ~(1 << previous)
        result = []
        while neighbors:
            w = (neighbors & -neighbors).bit_length() - 1
            neighbors &= neighbors - 1
            result.append(rooted[branches(w, u)])
        return tuple(sorted(result))

    if 2 * sizes[v] == k:
        u = parent[v]
        a, b = rooted[branches(u, v)], rooted[branches(v, u)]
        key = (-1, min(a, b), max(a, b))
    else:
        key = branches(v, v)
    return shapes[k][key]


def number(token):
    if not token.isdigit():
        raise ValueError("expected an unsigned decimal integer")
    return int(token)


def graph(k, fields, count=None):
    adj = tuple(map(number, fields))
    n = len(adj)
    if k < 2:
        if n:
            raise ValueError("empty levels may not carry masks")
        return adj, []
    if not k <= n <= MAX_LABELS:
        raise ValueError("wrong vertex count")
    edges = []
    for i, mask in enumerate(adj):
        if not mask or mask >> n or mask & (1 << i):
            raise ValueError("invalid mask, loop or isolated vertex")
        for j in range(i):
            if (mask >> j) & 1 != (adj[j] >> i) & 1:
                raise ValueError("asymmetric masks")
            if mask & (1 << j):
                edges.append((i, j))
    if len(edges) != (k * k // 4 if count is None else count):
        raise ValueError("wrong number of edges")
    return adj, edges


def difference(parent, child, word):
    if not child.adj:
        if word != b"-":
            raise ValueError("expected '-' for the empty injection")
        return parent.adj
    image = word.translate(DECODE)
    if (len(image) != len(child.adj) or max(image) >= len(parent.adj)
            or len(set(image)) != len(image)):
        raise ValueError("invalid injection")
    adj = list(parent.adj)
    for u, v in child.edges:
        i, j = image[u], image[v]
        if not adj[i] & (1 << j):
            raise ValueError("child edge absent from parent")
        adj[i] ^= 1 << j
        adj[j] ^= 1 << i
    return adj


def half(k):
    if k < 2:
        return ()
    return tuple(sum(1 << j for j in range(k) if i != j and i + j < k)
                 for i in range(k))


class Block:
    def __init__(self, k, fields):
        self.k = k
        self.adj, self.edges = graph(k, fields)
        self.moves = {}
        self.safe = 0

    def add(self, shape, child):
        if shape not in self.moves:
            self.moves[shape] = set()
        self.moves[shape].add(child)

    def close(self, language):
        # A bit at position t means that, after requesting t, every suffix
        # can be completed. The choice of child may depend on the suffix.
        for t, dest in list(self.moves.items()):
            if language.accepts(self.k - 2, tuple(sorted(dest))):
                self.safe |= 1 << t
                del self.moves[t]


class Language:
    """Universality from sets of earlier blocks. All sets are level-homogeneous."""
    def __init__(self, blocks, shapes):
        self.blocks = blocks
        self.all = [(1 << len(row)) - 1 for row in shapes]

    def accepts(self, k, state):
        if not state:
            return False
        if len(state) == 1:
            return self.blocks[state[0]].safe == self.all[k]
        return self.union(k, state)

    @lru_cache(maxsize=65536)
    def union(self, k, state):
        # For each first letter, one member may already cover all tails.
        # Only uncovered letters require an explicit union of destinations.
        holes = self.all[k]
        for i in state:
            holes &= ~self.blocks[i].safe
            if not holes:
                return True
        while holes:
            t = (holes & -holes).bit_length() - 1
            holes &= holes - 1
            target = set()
            for i in state:
                target.update(self.blocks[i].moves.get(t, ()))
            if not self.accepts(k - 2, tuple(sorted(target))):
                return False
        return True


def parse(stream, limit, rooted, shapes):
    blocks = []
    language = Language(blocks, shapes)
    last = [None] * (limit + 1)
    arcs = 0
    current = -1
    for line, record in enumerate(stream, 1):
        try:
            fields = record.split()
            if fields and fields[0] == b"G" and len(fields) >= 2:
                k = number(fields[1])
                if (k > limit or k not in (current, current + 1)
                        or (k < 2 and k == current)):
                    raise ValueError("invalid level sequence")
                if blocks:
                    blocks[-1].close(language)
                current = k
                last[k] = len(blocks)
                blocks.append(Block(k, fields[2:]))
            elif len(fields) == 2 and blocks:
                child_id = number(fields[0])
                if child_id >= len(blocks) - 1 or blocks[child_id].k != current - 2:
                    raise ValueError("expected earlier child two levels below")
                adj = difference(blocks[-1], blocks[child_id], fields[1])
                label = tree_shape(adj, current, rooted, shapes)
                blocks[-1].add(label, child_id)
                arcs += 1
            else:
                raise ValueError("malformed proof record")
        except ValueError as exc:
            raise ValueError(f"line {line}: {exc}") from exc
    if current != limit:
        raise ValueError("missing proof levels")
    blocks[-1].close(language)
    for k in (limit - 1, limit):
        if blocks[last[k]].adj != half(k):
            raise ValueError(f"last graph at level {k} is not H_{k}")
    for k in (limit - 1, limit):
        if not language.accepts(k, (last[k],)):
            raise ValueError(f"no continuation for some request at H_{k}")
    return blocks, arcs, language


def verify(stream, limit):
    if not 2 <= limit <= MAX_ORDER:
        raise ValueError(f"expected order 2 through {MAX_ORDER}")
    rooted, shapes = catalogue(limit)
    states, arcs, language = parse(stream, limit, rooted, shapes)
    blocks, unions = len(states), language.union.cache_info().misses
    return (f"ACCEPT K={limit} blocks={blocks} arcs={arcs} unions={unions}\n"
            f"Tree counts from 2 to {limit}: " + " ".join(str(len(s)) for s in shapes[2:]))


if __name__ == "__main__":
    if len(sys.argv) != 2 or not sys.argv[1].isascii() or not sys.argv[1].isdigit():
        sys.exit("usage: python3 stream.py ORDER < proof")
    try:
        print(verify(sys.stdin.buffer, int(sys.argv[1])))
    except ValueError as error:
        sys.exit(f"REJECT {error}")
