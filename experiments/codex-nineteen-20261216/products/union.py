"""Count the disjoint contributions of several existing order-19 proofs."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import argparse
import lzma
import runpy
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
SIDE = HERE.parent / "side"
PARITY = HERE.parents[2] / "certificates" / "erdos-743-parity"
sparse = runpy.run_path(str(HERE / "after.py"))
base = sparse["base"]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def graph(forest, rooted, n):
    g = []

    def add(children):
        v = len(g)
        g.append([])
        for t in children:
            w = add(rooted[t])
            g[v].append(w)
            g[w].append(v)
        return v

    add(forest)
    require(len(g) == n, "wrong tree size")
    return g


def inspect(g):
    """Identify shapes from the centroid catalogue, independently of leaf growth."""
    degrees = [len(a) for a in g]
    high = max(degrees)
    nonleaves = sum(d > 1 for d in degrees)
    hubs = sum(d > 2 for d in degrees)
    a = 0
    for _ in range(2):
        parent = {a: -1}
        order = [a]
        for v in order:
            for u in g[v]:
                if u != parent[v]:
                    order.append(u)
                    parent[u] = v
        a = order[-1]
    spine = []
    while a != -1:
        spine.append(a)
        a = parent[a]
    diam = len(spine)-1
    centers = spine[diam//2:diam//2+1+diam%2]

    def code(v, p):
        return '(' + ''.join(sorted(code(w, v) for w in g[v] if w != p)) + ')'

    flags = set()
    if nonleaves <= 5:
        flags.add("small")
    if nonleaves <= 3:
        flags.add("three")
    if hubs <= 1:
        flags.add("spider")
    if high <= 3:
        flags.add("subcubic")
    if len(g) - nonleaves <= 5:
        flags.add("few")
    if diam <= 4:
        flags.add("shallow")
    if diam == 4:
        loads = sorted(degrees[i]-1 for i in g[centers[0]] if degrees[i] > 1)
        if len(g) == 17 and loads in ([1, 2], [2, 2], [1, 4], [2, 4]):
            flags.add("arms")
        if len(g) == 19 and loads == [2, 3, 10]:
            flags.add("grow")
    if diam == 5 and nonleaves == 4 and all(degrees[i] == 2 for i in centers):
        flags.add("split")
    if len(g) == 17 and (high >= 13 or diam <= 3 or "arms" in flags):
        flags.add("column")
    return min(code(v, -1) for v in centers), flags


def translate(exe, pairs):
    raw = sparse["encode"](pairs)
    other = subprocess.check_output([exe, "--reverse"], input=raw)
    require(subprocess.check_output([exe, "--translate"], input=other) == raw, "bad round trip")
    return [tuple(map(int, line.split())) for line in other.splitlines()]


def classify(exe, pairs):
    side = list(map(int, (SIDE / "rows.txt").read_text().split()))
    rows = pairs + [(0, i) for i in side]
    ranks = translate(exe, rows)
    cross = [(i, j) for i, (_, j) in zip(side, ranks[len(pairs):])]
    digest = sha256(sparse["encode"](cross)).hexdigest()
    require(digest == "7bf7e162623acc875576e2b96192278780d77a060bdeaf66bb9e0bb8de2a8910",
            "different side-host rows")
    inv = runpy.run_path(str(PARITY / "stream.py"))
    rooted, shapes = inv["catalogue"](19)
    branches = list(rooted)
    table = {}
    for idx, n in enumerate((19, 17)):
        free = list(shapes[n])
        counts = Counter()
        known = {}
        for labels, keys in zip(rows, ranks):
            i = labels[idx]
            if i not in known:
                g = graph(free[keys[idx]], branches, n)
                # For a 17-tree donor, a spanning vertex with a leaf
                # neighbor needs a donor vertex of complementary degree.
                if n == 19:
                    choices = {18-len(a) for a in g if any(len(g[v]) == 1 for v in a)}
                else:
                    choices = {len(a) for a in g}
                known[i] = (*inspect(g), choices)
                counts.update(known[i][1])
        require(len({key for key, _, _ in known.values()}) == len(known), "duplicate shape")
        print(n, len(known), "examined", dict(sorted(counts.items())), flush=True)
        table[n] = known
    return table[19], table[17], set(side)


def inventory():
    inv = runpy.run_path(str(PARITY / "stream.py"))
    rooted, shapes = inv["catalogue"](19)
    branches = list(rooted)
    tables = []
    for n in (19, 17):
        counts, flags = Counter(), Counter()
        for tree in shapes[n]:
            _, tags = inspect(graph(tree, branches, n))
            counts.update(tags)
            flags[frozenset(tags)] += 1
        print(n, dict(sorted(counts.items())), flush=True)
        tables.append(flags)
    names = ("mixed", "low", "small")
    totals = Counter()
    overlap = Counter()
    for a, nr in tables[0].items():
        for b, nb in tables[1].items():
            hit = [k for k in names if matches(k, a, b)]
            if hit:
                totals["union"] += nr*nb
                for i, name in enumerate(hit):
                    totals[name] += nr*nb
                    for other in hit[i+1:]:
                        overlap[(name, other)] += nr*nb
    require(totals == {"mixed": 323076, "low": 140771040, "small": 2911530, "union": 143943045},
            "wrong family sizes")
    require(overlap == {("mixed", "low"): 12276, ("mixed", "small"): 50325},
            "wrong family overlaps")
    print(totals)
    print("Pairwise intersections", dict(overlap), "and no others")
    return totals


def matches(rule, a, b):
    options = {"mixed":{"shallow", "spider"}, "low":{"subcubic", "few"}, "small":{"small"}}
    subset = options[rule]
    return bool(a & subset) and bool(b & subset)


def supplement(path, n, digest):
    """Check the row list returned by an already verified WEAVE1 proof."""
    if not path:
        return set()
    rows = []
    lines = path.read_bytes().splitlines()
    require(lines and lines[0].startswith(b"universal 0 "), "expected a verified WEAVE1 report")
    for line in lines:
        if line.startswith(b"universal "):
            continue
        a, b = map(int, line.split())
        require(line == f"{a} {b}".encode("ascii"), "noncanonical report")
        rows.append((a, b))
    sparse["confirm"](sorted(rows), n, digest)
    require(len(set(rows)) == n, "duplicate supplementary pair")
    return set(rows)


def combine(pairs, translator, mixed, other):
    red, blue, side = classify(translator, pairs)
    placed = set(subprocess.check_output(["node", SIDE / "place.js", "--list"], text=True).splitlines())
    require(len(placed) == 11979, "wrong placement list")
    extra = subprocess.check_output(["node", HERE.parent / "escape3" / "rows3.js", "--list"],
                                    text=True)
    wider = {s for s in extra.splitlines() if len(s) == 38 and set(s) == set("()")}
    require(len(wider) == 15021, "wrong width-four list")
    require(sha256((HERE / "singles.txt").read_bytes()).hexdigest() ==
            "3c414998c02e9b3dc24b7a955e36724599c484fa0b2d4f000dd55c6750cc7add", "changed singles")
    singles = {tuple(map(int, s.split()[:2])) for s in (HERE / "singles.txt").read_text().splitlines()}
    require(len(singles) == 452, "wrong placement count")
    pending = set(pairs)
    require(len(pending) == len(pairs), "repeated pair")

    def credit(title, eligible):
        hits = {(r, b) for r, b in pairs if eligible(r, b)}
        print(title, "eligible", len(hits), "new", len(hits & pending))
        pending.difference_update(hits)

    credit("columns", lambda r, b: "column" in blue[b][1])
    for rule in ("three", "split", "grow"):
        credit(rule, lambda r, b: rule in red[r][1])
    for rule in ("subcubic", "few", "spider", "shallow"):
        credit(rule, lambda r, b: rule in red[r][1] and rule in blue[b][1])
    credit("singles", lambda r, b: (r, b) in singles)
    credit("windows", lambda r, b: red[r][0] in wider)
    for label, name, count, digest in (
            ("conditioned", "shape3.txt", 183, "1704db8060cdbd3fdb0888b7a3f9003b4f04485a959ec4ad5aa4c219d01c78b3"),
            ("fifth", "fifth.txt", 45, "da334d13f61b55ef3bd3de055429185f6b52850d6900f33b0efa4351005160e8"),
            ("transfer", "transfer17.txt", 28, "e069fb1e64f7eb8b36a7239d5835efdb3c52d8246c50b7a7b64e23eac3e0a255")):
        raw = (HERE.parent / "escape3" / name).read_bytes()
        selected = {tuple(map(int, line.split())) for line in raw.splitlines()}
        require(sha256(raw).hexdigest() == digest and len(selected) == count, "different pair list")
        credit(label, lambda r, b: (r, b) in selected)
    credit("single donor", lambda r, b: red[r][2] & blue[b][2])
    credit("side", lambda r, b: b in side and red[r][0] in placed)
    credit("supplement A", lambda r, b: (r, b) in mixed)
    credit("supplement B", lambda r, b: (r, b) in other)
    for family in ("mixed", "low", "small"):
        gaps = [(r, b) for r, b in pending if matches(family, red[r][1], blue[b][1])]
        print(family, "unresolved", len(gaps))
        if (mixed and family == "mixed") or (other and family != "mixed"):
            require(not gaps, "incomplete family")
    return sorted(pending)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("remaining", type=Path, help="checkpoint from after.py")
    parser.add_argument("--mixed", type=Path, help="verified pair list for the mixed supplement")
    parser.add_argument("--other", type=Path, help="verified pair list for the second supplement")
    parser.add_argument("--write-final", type=Path)
    parser.add_argument("--inventory", action="store_true", help="also enumerate full family sizes")
    args = parser.parse_args()
    if args.inventory:
        inventory()
    raw = lzma.decompress(args.remaining.read_bytes())
    rows = [tuple(map(int, s.split())) for s in raw.splitlines()]
    sparse["confirm"](rows, 20938, "5aaf0fe16e5d1303331179da734436ea2eea9ff05408edfc72a3c3d7b4178771")
    require(sparse["encode"](rows) == raw, "non-canonical input")
    print("Assuming the product, shape and placement proofs in union.md")
    mixed = supplement(args.mixed, 634, "874d45baffbbf87dd4f2005e0ecbc1b7a276d7ef436e583ab2906b899504e61f")
    other = supplement(args.other, 55, "6a4b3f95aaed6a8530e968d57923aaf54e30fb7d96cc0a5b4d72e79061c750aa")
    with tempfile.TemporaryDirectory() as tmp:
        translator = base.compile_program(Path(tmp), "ranks")
        remaining = combine(rows, translator, mixed, other)
    sparse["summary"](remaining)
    final = sparse["encode"](remaining)
    print("Remaining SHA-256", sha256(final).hexdigest())
    if args.write_final:
        with args.write_final.open("xb") as f:
            f.write(lzma.compress(final))


if __name__ == "__main__":
    main()
