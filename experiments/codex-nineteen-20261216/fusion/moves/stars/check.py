"""Check products of even tree shapes for the star transfers in README.md."""
from collections import Counter, defaultdict
from pathlib import Path
import sys


def require(ok, text):
    if not ok:
        raise ValueError(text)


def members(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask -= bit


def bits(labels):
    return sum(1 << v for v in labels)


def half(n, reverse=False):
    return tuple(bits(j for j in range(n) if i != j and ((i+j < n) != reverse))
                 for i in range(n))


def key(a):
    """Check the tree and return a canonical encoding at its center(s)."""
    n = len(a)
    require(sum(bin(u).count("1") for u in a) == 2 * n - 2, "wrong tree size")
    rem = list(a)
    live = (1 << n) - 1
    while live & (live-1):
        leaves = bits(i for i in members(live) if rem[i] and not rem[i] & (rem[i]-1))
        require(leaves, "cycle or isolated labels")
        if leaves == live:
            require(bin(live).count("1") == 2, "disconnected")
            break
        live ^= leaves
        for i in members(live):
            rem[i] &= live

    def rooted(i, parent=0):
        return "(" + "".join(sorted(rooted(j, 1 << i) for j in members(a[i] & ~parent))) + ")"

    return min(rooted(i) for i in members(live))


def placements(n, choices):
    """A composition gives a concrete copy of H_(n-2). Subtract it."""
    original, lower = half(n), half(n-2)
    for b in choices:
        f = list(range(n))
        j = 0
        for i in range(1, n-1):
            if i == n-2 or b >> (i-1) & 1:
                t = i + (2*i > n-2)
                f[j] = t
                j = t
        # Old vertex to single bit of the next host, zero if removed.
        transfer = tuple(1 << (v-1) if v < n-1 else 0 for v in f)
        images = [0] * (n-2)
        for i, bit in enumerate(transfer):
            if bit:
                images[bit.bit_length()-1] = i
        require(len(set(images)) == n-2 and sum(transfer) == (1 << (n-2))-1,
                "not an injection")
        a = list(original)
        for i, x in enumerate(images):
            needed = bits(images[j] for j in members(lower[i]))
            require(not (needed & ~a[x]), "not a subgraph")
            a[x] ^= needed
        yield b, transfer, a, key(a)


# Phase 0 has the new vertex as center. Phases 1 and 2 have a new hub,
# before and after the star at the old center has been selected.
def advance(s, role, root, leaves, transfer=None):
    phase, pending, used = s
    p = 1 << root
    if not role:
        if phase != 1 or (p & (pending | used)) or pending & ~leaves or leaves & used:
            return
        used |= p | pending
        pending = leaves & ~pending
        phase = 2
    else:
        if leaves & (pending | used):
            return
        if phase == 2:
            if not p & pending:
                return
            pending ^= p
            used |= p
        elif p & (pending | used):
            return
        elif phase == 1:
            pending |= p
        else:
            used |= p
        used |= leaves
    if transfer:
        nxt = 0
        for i in members(pending):
            if not transfer[i]:
                return
            nxt |= transfer[i]
        pending = nxt
        used = sum(transfer[i] for i in members(used))
    return phase, pending, used


def fits(got, target):
    """The last mask can conservatively forbid more labels than were used."""
    return got is not None and got[:2] == target[:2] and not (got[2] & ~target[2])


def read_line(line):
    shape, hub, roles, first, final, *data = line.split()
    loads = [int(x, 16) for x in shape]
    hub, first, final = int(hub, 16), int(first), int(final)
    require(sum(loads)+len(loads) == 18 and min(loads) >= 1, "bad shape")
    require(loads == sorted(loads, reverse=True), "load order")
    q = len(loads)
    require(3 <= q <= 9 and len(data) == 2*(q-2), "wrong length")
    if hub:
        loads.remove(hub)
        loads.append(0)
    seq = [int(x, 16) for x in roles]
    require(Counter(loads) == Counter(seq), "wrong roles")
    requests = []
    n = 18
    s = (int(bool(hub)), 0, 0)
    for i, role in enumerate(seq):
        d = role or q-1
        if i in (0, q-1):
            z = first if not i else final
            require(0 <= z < n, "wrong root")
            m = half(n, not i)[z]
            require(bin(m).count("1") == d, "wrong boundary degree")
            s = advance(s, role, z, m)
            require(s, "bad boundary transfer")
        else:
            p, used = map(int, data[2*i-2:2*i])
            require(0 <= p < 1 << (n-2) and 0 <= used < 1 << (n-2)
                    and not (p & used), "bad mask")
            t = (2 if not role else s[0], p, used)
            requests.append((n, s, role, d, t))
            s = t
            n -= 2
    require(s[0] != 1 and not s[1], "unsatisfied centers")
    return shape, requests, (seq, first, final)


def census(queries):
    """Check every composition once per order, deduplicating tree shapes."""
    count = {}
    examples = {}
    for n in sorted({q[0] for q in queries}, reverse=True):
        by_size = defaultdict(list)
        hits = {}
        for q in queries:
            if q[0] == n:
                by_size[q[3]].append(q)
                hits[q] = set()
        ids = {}
        for b, transfer, tree, code in placements(n, range(1 << (n-3))):
            index = ids.setdefault(code, len(ids))
            for root, m in enumerate(tree):
                for q in by_size.get(bin(m).count("1"), ()):
                    _, s, role, _, target = q
                    if index not in hits[q] and fits(advance(s, role, root, m, transfer), target):
                        hits[q].add(index)
                        examples.setdefault(q, (b, root))
        for q, values in hits.items():
            require(values, "empty transition")
            count[q] = len(values)
    return count, examples


def example(shape, queries, controls, examples):
    """Also check one actual 19-label edge partition per product."""
    _, first, last = controls
    blocks = [(half(18, True), list(range(18)), first)]
    positions = list(range(18))
    for q in queries:
        b, root = examples[q]
        _, transfer, tree, _ = next(placements(q[0], [b]))
        blocks.append((tree, positions, root))
        positions = [positions[transfer.index(1 << v)] for v in range(len(tree)-2)]
    blocks.append((half(len(positions)), positions, last))
    remainder = {(i, j) for i in range(19) for j in range(i+1, 19)}
    for graph, pos, root in blocks:
        labels = pos.copy()
        labels[root] = 18
        for i, m in enumerate(graph):
            for j in members(m):
                if i < j:
                    remainder.remove(tuple(sorted((labels[i], labels[j]))))
    actual = [0] * 19
    for i, j in remainder:
        actual[i] |= 1 << j
        actual[j] |= 1 << i
    want = [0] * 19
    u = 1
    for v in shape:
        d = int(v, 16)
        want[0] |= 1 << u
        want[u] = 1 | bits(range(u+1, u+1+d))
        for i in range(u+1, u+1+d):
            want[i] = 1 << u
        u += d+1
    require(key(actual) == key(want), "wrong remainder")


def self_test():
    s = (1, 1, 2)
    require(advance(s, 2, 0, 12) is None, "reused a hub")
    require(advance(s, 2, 2, 9) is None, "reused a pending hub as a leaf")
    require(advance(s, 2, 2, 10) is None, "reused a previous leaf")
    require(advance(s, 0, 2, 24) is None, "lost a hub at the center")
    require(advance(s, 0, 2, 9) == (2, 8, 7), "wrong remaining hub")
    require(advance((2, 8, 7), 1, 4, 32) is None, "wrong later hub")
    require(advance(s, 2, 2, 24, (0, 2, 1, 4, 0)) is None, "deleted a pending hub")
    require(not fits((1, 1, 6), (1, 1, 4)), "forgot a forbidden position")


def main():
    self_test()
    lines = Path(__file__).with_name("families.txt").read_text().splitlines()
    rows = [read_line(line) for line in lines if line.strip()]
    require(len({s for s, _, _ in rows}) == len(rows), "duplicate shape")
    if len(sys.argv) > 1:
        rows = [row for row in rows if row[0] in sys.argv[1:]]
        require(len(rows) == len(set(sys.argv[1:])), "unknown shape")
    counts, examples = census({q for _, qs, _ in rows for q in qs})
    for shape, qs, controls in rows:
        example(shape, qs, controls, examples)
        product = 1
        for q in qs:
            product *= counts[q]
        print(shape, *(counts[q] for q in qs), "=", product)
    print("Checked", len(rows), "products")


if __name__ == "__main__":
    main()
