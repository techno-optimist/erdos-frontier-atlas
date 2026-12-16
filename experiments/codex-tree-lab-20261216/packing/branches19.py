"""Order 19 with a degree-13 vertex at order 17. See branches19.md."""
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
from subprocess import Popen, PIPE, run
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import leaves19
from leaves19 import CERT, require, stream

ROOTED, SHAPES = stream.catalogue(17)


def shape(adj, k):
    return stream.tree_shape(adj, k, ROOTED, SHAPES)


def put(adj, a, b):
    require(a != b and not adj[a] & (1 << b), "invalid new edge")
    adj[a] |= 1 << b
    adj[b] |= 1 << a


def remove(adj, word, k):
    points = word.translate(stream.DECODE)
    require(len(points) == 2*(k-1) and max(points) < len(adj), "wrong tree size")
    tree = [0]*len(adj)
    for i in range(0, len(points), 2):
        a, b = points[i:i+2]
        put(tree, a, b)
        require(adj[a] & (1 << b), "edge not available")
        adj[a] ^= 1 << b
        adj[b] ^= 1 << a
    return shape(tree, k)


def patterns():
    # Choose the parents of the three non-neighbors of the center.
    # The other thirteen old vertices have a direct edge to the center.
    codes = set()
    for a in range(13):
        for b in range(14):
            for c in range(15):
                t = [0]*17
                for v in range(13):
                    put(t, 16, v)
                for v, parent in enumerate((a, b, c), 13):
                    put(t, parent, v)
                codes.add(shape(t, 17))
    require(len(codes) == 7, "expected seven shapes")
    return sorted(codes)


def exchange(block, word):
    # Old labels 0..r-1, outside representative r, center r+1.
    # Use 17 as the center in the separate full-size tree below.
    r = len(block.adj)
    point = word.translate(stream.DECODE)
    require(r <= 16 and len(point) == 9 and max(point[:6]) < r
            and max(point[6:]) <= r, "invalid exchange")
    host = list(block.adj) + [0, 0]
    piece = [0]*18
    for i in (0, 2, 4):
        a, b = point[i:i+2]
        put(piece, a, b)
        require(host[a] & (1 << b), "edge outside the donor graph")
        host[a] ^= 1 << b
        host[b] ^= 1 << a
    for v in point[6:]:
        put(host, r+1, v)
    # Compute the missing-label mask from the actual edits. Every
    # label outside the graph is equivalent before the move.
    # If a new outside spoke was borrowed, keep the orientation
    # selected by the writer. Other orientations can give different trees.
    if r in point[6:]:
        allowed = set(point[1:6:2]).difference(point[6:])
    else:
        allowed = set(range(r+1)).difference(point)
    marks = 0
    code = None
    for w in allowed:
        require(w not in point[6:], "missing spoke used")
        tree = piece.copy()
        for v in range(17):
            if v != w and v not in point[6:]:
                put(tree, 17, v)
        t = shape(tree, 17)
        require(code in (None, t), "inconsistent pattern")
        code = t
        marks |= 1 << w
    require(marks, "exchange never yields a tree")
    return SimpleNamespace(adj=tuple(host)), code, marks


def verify_nines(source, graphs, sevens, patterns, stats):
    all_tails = (1 << (47*33)) - 1
    gaps = defaultdict(dict)
    @lru_cache(maxsize=4096)
    def entry(z, word):
        return exchange(graphs[z], word)

    def state(z):
        return {code: [0]*(len(graphs[z].adj)+1) for code in patterns}

    def close(z, done):
        for code, by_mark in done.items():
            for w, covered in enumerate(by_mark):
                absent = all_tails ^ covered
                while absent:
                    low = absent & -absent
                    key = code, low.bit_length()-1
                    gaps[z][key] = gaps[z].get(key, 0) | 1 << w
                    absent ^= low

    current = 0
    done = state(0)
    for line in source:
        if line == b"LIFT\n":
            break
        head, word, tag, *rest = line.split()
        z = stream.number(head)
        if z != current:
            require(z == current+1, "invalid block order")
            close(current, done)
            current = z
            done = state(z)
        h, code, mask = entry(z, word)
        stats[tag] += 1
        if tag in (b"U", b"S"):
            addr, injection = rest
            child = (graphs if tag == b"U" else sevens)[stream.number(addr)]
            left = stream.difference(h, child, injection)
            if tag == b"U":
                require(not any(left), "incomplete universal block")
                bits = all_tails
            else:
                k = shape(left, 9)
                bits = ((1 << 33)-1) << (33*k)
        else:
            require(tag == b"D", "unknown record")
            nine, seven, five = rest
            left = list(h.adj)
            k = remove(left, nine, 9)
            i = remove(left, seven, 7)
            j = remove(left, five, 5)
            shape(left, 3)
            bits = 1 << (33*k+3*i+j)
        row = done[code]
        while mask:
            low = mask & -mask
            row[low.bit_length()-1] |= bits
            mask ^= low
    else:
        raise ValueError("missing level-eleven boundary")
    require(current+1 == len(graphs), "missing level-nine block")
    close(current, done)
    return gaps


def transport(row, word, n):
    image = word.translate(stream.DECODE)
    outside = ((1 << (n+1))-1) ^ sum(1 << v for v in image)
    for key, bits in row.items():
        lost = outside if bits >> len(image) else 0
        for v, x in enumerate(image):
            if bits & (1 << v):
                lost |= 1 << x
        if lost:
            yield key, lost


def verify_lift(source, graphs, elevens, gaps, stats):
    # The same 11-tree may have several possible placements. Intersect
    # the gaps after transporting each one to the eleven-level labels.
    seen = [0]*len(elevens)
    holes = {}
    for line in source:
        if line == b"LAST\n":
            break
        if line.startswith(b"F "):
            _, a, word, el, nine, seven, five = line.split()
            i = stream.number(a)
            host, code, mask = exchange(elevens[i], word)
            left = list(host.adj)
            t = remove(left, el, 11)
            k = remove(left, nine, 9)
            j = remove(left, seven, 7)
            l = remove(left, five, 5)
            shape(left, 3)
            pair, key = (i, t), (code, 33*k+3*j+l)
            stats[b"F"] += 1
            lost = holes.get(pair, {})
            if key in lost:
                lost[key] &= ~mask
                if not lost[key]:
                    del lost[key]
                if not lost:
                    holes.pop(pair, None)
            continue
        tag, a, b, word = line.split()
        require(tag in (b"P", b"A"), "unknown lift")
        stats[tag] += 1
        i, z = stream.number(a), stream.number(b)
        block = elevens[i]
        t = shape(stream.difference(block, graphs[z], word), 11)
        lost = dict(transport(gaps.get(z, {}), word, len(block.adj)))
        pair = i, t
        if seen[i] & (1 << t):
            old = holes.get(pair, {})
            lost = {k: v & old[k] for k, v in lost.items() if v & old.get(k, 0)}
        if lost:
            holes[pair] = lost
        else:
            holes.pop(pair, None)
        seen[i] |= 1 << t
    else:
        raise ValueError("missing terminator")
    for block, covered in zip(elevens, seen):
        require(not block.moves and not block.safe & ~covered, "lost eleven-tree choice")
    return holes


def last_level(source, blocks, elevens, holes, stats):
    # This partial block is never used directly by the upper proofs.
    # Check every occurrence of it as the child of a thirteen-level block.
    child = blocks[20198]
    require(child is elevens[1318] and child.safe != (1 << len(SHAPES[11]))-1,
            "unexpected exceptional graph")
    require(len(holes) == 1 and next(iter(holes))[0] == 1318, "unexpected holes")
    (_, t), row = next(iter(holes.items()))
    thirteens = [b for b in blocks if b.k == 13]
    need = set()
    for at, word in child.parents:
        b = blocks[at]
        require(b.k == 13, "invalid predecessor")
        previous = shape(stream.difference(b, child, word), 13)
        for key, marks in transport(row, word, len(b.adj)):
            while marks:
                low = marks & -marks
                need.add((b, previous, t, key, low))
                marks ^= low
    require(len(need) == 10, "unexpected final request count")
    for line in source:
        if line == b"END\n":
            require(next(source, None) is None, "trailing data")
            break
        tag, a, word, thirteen, eleven, nine, seven, five = line.split()
        require(tag == b"R", "expected final placement")
        block = thirteens[stream.number(a)]
        host, code, mask = exchange(block, word)
        left = list(host.adj)
        previous = remove(left, thirteen, 13)
        t = remove(left, eleven, 11)
        k = remove(left, nine, 9)
        j = remove(left, seven, 7)
        l = remove(left, five, 5)
        shape(left, 3)
        key = code, 33*k+3*j+l
        while mask:
            low = mask & -mask
            need.discard((block, previous, t, key, low))
            mask ^= low
        stats[tag] += 1
    else:
        raise ValueError("missing terminator")
    require(not need, "missing final placement")


def check(blocks):
    sevens = [b for b in blocks if b.k == 7][:22]
    graphs = [b for b in blocks if b.k == 9]
    elevens = [b for b in blocks if b.k == 11]
    require([len(x) for x in (sevens, graphs, elevens)] == [22, 572, 2657],
            "unexpected block counts")
    for b in graphs + sevens:
        require(b.safe == (1 << len(SHAPES[b.k]))-1, "incomplete lower block")
    codes = patterns()
    stats = Counter()
    with TemporaryDirectory() as tmp:
        binary = str(Path(tmp) / "branches19")
        run(["c++", "-O3", "-std=c++17", "-I", str(CERT),
             str(HERE / "branches19.cpp"), "-o", binary], check=True)
        with Popen([binary], cwd=CERT, stdout=PIPE) as proc:
            try:
                gaps = verify_nines(proc.stdout, graphs, sevens, codes, stats)
                print("Order-nine gaps", sum(map(len, gaps.values())), flush=True)
                holes = verify_lift(proc.stdout, graphs, elevens, gaps, stats)
                final = list(proc.stdout)
                last_level(iter(final), blocks, elevens, holes, stats)
                # Remove one real placement but keep the terminator.
                try:
                    last_level(iter(final[1:]), blocks, elevens, holes, Counter())
                except ValueError as exc:
                    require(str(exc) == "missing final placement", "unexpected rejection")
                else:
                    raise ValueError("deletion went undetected")
                print("PASS missing-placement control")
            finally:
                proc.stdout.close()
            require(proc.wait() == 0, "generator failed")
    print("Witness counts", dict(stats))
    print("All eleven-level exceptions resolved at thirteen")
    print("PASS seven new shapes")


def same_prefix(digest):
    """Check the order-17 pendant route with exactly the same lower proof."""
    import odd
    from hashlib import sha256

    def compare(source):
        state = sha256()
        for line in source:
            if line == b"PAIRS\n":
                require(state.digest() == digest, "different order-17 lower stream")
                yield line
                yield from source
                return
            state.update(line)
            yield line
        raise ValueError("missing order-17 boundary")

    with TemporaryDirectory() as tmp:
        binary = str(Path(tmp) / "paired")
        run(["c++", "-O3", "-std=c++17", str(CERT / "pair.cpp"), "-o", binary],
            check=True)
        with Popen([binary, "hosts15.txt", "extra17.txt", "rectangles.txt",
                    "splits.txt"], cwd=CERT, stdout=PIPE) as proc:
            try:
                result = odd.verify(compare(proc.stdout))
            finally:
                proc.stdout.close()
            require(proc.wait() == 0 and result["verified"], "unverified odd half")
    print("PASS common lower proof", digest.hex())


if __name__ == "__main__":
    leaves19.controls()
    verified = leaves19.run()
    same_prefix(verified[0].digest)
    check(verified)
