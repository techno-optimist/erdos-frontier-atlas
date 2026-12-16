"""Independent diagnostic for the order-18 C records. Python 3.9+ and C++17.

Run python3 -IB union_check.py --cert DIR --routes FILE

DIR holds replay.cpp, trees.hpp and extra16.txt from erdos-743-parity.
The order-16 proof must already have verified the level-12 U hosts.
FILE may contain just C records or a mixture with X, Y and D records.
Only the C unions are checked here. No other coverage is inferred.

Each C record colors all edges of H18. For each resulting pair of trees,
the union of its records must realize every 14-tree by leaving one of the
specified 12-hosts. C++ supplies actual injections. Python checks their
edges and compares the resulting tree words with a fresh inventory.
"""
from argparse import ArgumentParser
from collections import defaultdict
from itertools import chain, combinations_with_replacement
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from typing import NamedTuple


PRODUCER = r"""
#define PARITY_LIBRARY
#include "replay.cpp"

// Input is a single pair's normalized list of children and residual graphs.
// The shape index serves only to suppress duplicate output. The caller
// receives the original line, child ID and images, without any shape IDs.
Graph read_graph(int count) {
    Graph g;
    need(bool(cin>>g.n) && g.n>0 && g.n<=18, "graph size");
    for (int j=0; j<g.n; ++j) need(bool(cin>>g.a[j]), "mask");
    need(g.edges()==count, "edge count");
    return g;
}

int main() try {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    Catalogue db(14);
    vector<bool> seen(db.tree[14].size());
    map<int,Graph> lower;
    int n,id,line;
    need(bool(cin>>n) && n>0, "missing children");
    for (int j=0; j<n; ++j) {
        need(bool(cin>>id), "missing child ID");
        lower.emplace(id,read_graph(36));
    }
    while (cin>>line) {
        const Graph host=read_graph(49);
        int length;
        need(bool(cin>>length) && length>0, "missing choices");
        for (int j=0; j<length; ++j) {
            need(bool(cin>>id), "missing choice");
            const auto& child=lower.at(id);
            auto report=[&](int shape,const Arr& image) {
                if (seen.at(shape)) return;
                seen[shape]=true;
                cout<<line<<' '<<id;
                for (int k=0; k<child.n; ++k) cout<<' '<<image[k];
                cout<<'\n';
            };
            Embeddings(host,child,14,db,report).run();
        }
    }
    need(cin.eof() && bool(cout), "stream error");
    return 0;
} catch (const exception& e) {
    cerr<<e.what()<<'\n';
    return 1;
}
"""


class Route(NamedTuple):
    line: int
    edges: frozenset
    children: tuple


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def number(token):
    require(token.isascii() and token.isdecimal(), "invalid unsigned integer")
    return int(token)


def read_bank(path):
    """Preserve the order of 12 U records, independently of all other levels."""
    bank = []
    with path.open(encoding="ascii") as source:
        for line, raw in enumerate(source, 1):
            head, colon, _ = raw.partition(":")
            fields = head.split()
            if fields[:2] != ["12", "U"]:
                continue
            a = tuple(map(number, fields[2:]))
            n = len(a)
            error = f"bad level-12 graph at {path.name} line {line}"
            require(colon and 12 <= n <= 18, error)
            for u, mask in enumerate(a):
                require(0 < mask < 1 << n and not mask & (1 << u), error)
                for v in range(u):
                    require(((mask >> v) & 1) == ((a[v] >> u) & 1), error)
            require(sum(bin(m).count("1") for m in a) == 72, error)
            bank.append(a)
    require(len(bank) == 4432, "expected exactly 4432 level-12 U records")
    return bank


def tree_word(edges, n):
    """Ignore isolated labels. Validate a tree and root it at its center."""
    require(len(edges) == n-1, "wrong edge count")
    adj = defaultdict(set)
    for u, v in edges:
        require(0 <= v < u < 18, "invalid edge")
        adj[u].add(v)
        adj[v].add(u)
    require(len(adj) == n, "wrong support")
    reached = {next(iter(adj))}
    queue = list(reached)
    for v in queue:
        for u in adj[v] - reached:
            reached.add(u)
            queue.append(u)
    require(len(reached) == n, "disconnected difference")

    def word(v, parent):
        branches = sorted(word(u, v) for u in adj[v] if u != parent)
        return "(" + "".join(branches) + ")"

    live = set(adj)
    while len(live) > 2:
        live -= {v for v in live if len(adj[v] & live) == 1}
    return min(word(v, None) for v in live)


def inventory():
    """Construct free trees by centroids, independently of leaf extension."""
    rooted = {1: [()]}

    # Each branch is identified by (number of vertices, index at that size).
    # Nondecreasing choices with repetition give every unordered forest.
    def forests(total, cap, start=(1, 0)):
        if not total:
            yield ()
            return
        for n in range(start[0], min(total, cap) + 1):
            first = start[1] if n == start[0] else 0
            for j in range(first, len(rooted[n])):
                for rest in forests(total-n, cap, (n, j)):
                    yield (rooted[n][j],) + rest

    for n in range(2, 8):
        rooted[n] = list(forests(n-1, n-1))

    # A unique centroid has no branch of size seven. Two centroids split
    # the tree into two rooted halves joined by the edge between centroids.
    unique = forests(13, 6)
    double = (a + (b,) for a, b in combinations_with_replacement(rooted[7], 2))
    trees = set()
    for branches in chain(unique, double):
        edges = []

        def append(forest, parent):
            for child in forest:
                vertex = len(edges) + 1
                edges.append((vertex, parent))
                append(child, vertex)

        append(branches, 0)
        trees.add(tree_word(edges, 14))
    require(len(trees) == 3159, "unexpected 14-tree inventory")
    return trees


def decode(word):
    """Expand each base-27 symbol to three trits, most significant first."""
    if len(word) == 29 and word[9] == word[19] == "+":
        word = word[:9] + word[10:19] + word[20:]
    require(len(word) == 27, "wrong partition length")
    trits = []
    alphabet = "abcdefghijklmnopqrstuvwxyz."
    for letter in word.replace("_", "."):
        require(letter in alphabet, "invalid partition character")
        x = alphabet.index(letter)
        trits.extend((x // 9, x // 3 % 3, x % 3))
    edges = [(u, v) for u in range(18) for v in range(u) if u+v <= 17]
    require(len(edges) == len(trits) == 81, "wrong partition size")
    colors = [set(), set(), set()]
    for e, color in zip(edges, trits):
        colors[color].add(e)
    pair = tree_word(colors[1], 18), tree_word(colors[2], 16)
    require(len(colors[0]) == 49, "wrong residual size")
    return pair, frozenset(colors[0])


def read_routes(path, bank):
    groups = defaultdict(dict)
    with path.open(encoding="ascii") as routes:
        for line, raw in enumerate(routes, 1):
            fields = raw.split()
            if not fields or fields[0].startswith("#") or fields[0] in ("X", "Y", "D"):
                continue
            try:
                require(len(fields) >= 3 and fields[0] == "C", "invalid C record")
                pair, edges = decode(fields[1])
                choices = tuple(map(number, fields[2:]))
                require(max(choices) < len(bank), "unknown child")
                groups[pair][line] = Route(line, edges, choices)
            except ValueError as exc:
                raise ValueError(f"{path.name} line {line} has {exc}") from exc
    require(groups, "no C records supplied")
    return groups


def payload(group, bank):
    """Only send the referenced children. No additional input files are needed."""
    selected = sorted({i for row in group.values() for i in row.children})
    yield (len(selected),)
    for i in selected:
        yield (i, len(bank[i]), *bank[i])
    for row in group.values():
        masks = [0] * 18
        for u, v in row.edges:
            masks[u] |= 1 << v
            masks[v] |= 1 << u
        while not masks[-1]:
            masks.pop()
        yield (row.line, len(masks), *masks, len(row.children), *row.children)


def placed(row, child, image):
    require(len(image) == len(child) == len(set(image)) and
            all(0 <= v < 18 for v in image), "invalid injection")
    rest = set(row.edges)
    for u, a in enumerate(child):
        for v in range(u):
            if a & (1 << v):
                i, j = image[u], image[v]
                edge = (max(i, j), min(i, j))
                require(edge in rest, "absent child edge")
                rest.remove(edge)
    return tree_word(rest, 14)


def check_pair(exe, group, bank, expected):
    # Keeping one pair per process bounds the witness stream independently
    # of the number of pairs and prevents selections leaking across pairs.
    data = "".join(" ".join(map(str, row)) + "\n" for row in payload(group, bank))
    process = subprocess.run([str(exe)], input=data, stdout=subprocess.PIPE,
                             encoding="ascii", check=True)
    seen = set()
    for raw in process.stdout.splitlines():
        line, index, *image = map(number, raw.split())
        require(line in group and index in group[line].children, "unlisted placement")
        try:
            seen.add(placed(group[line], bank[index], image))
        except ValueError as exc:
            raise ValueError(f"line {line}, child {index} has {exc}") from exc
    require(seen == expected,
            f"incomplete union starting on line {min(group)}, "
            f"{len(expected - seen)} missing and {len(seen - expected)} unexpected")


def check(cert, routes):
    bank = read_bank(cert / "extra16.txt")
    groups = read_routes(routes, bank)
    expected = inventory()
    with TemporaryDirectory() as directory:
        exe = Path(directory) / "embeddings"
        subprocess.run(["c++", "-O3", "-std=c++17", "-I", str(cert), "-x", "c++",
                        "-", "-o", str(exe)], input=PRODUCER, cwd=cert,
                       encoding="ascii", check=True)
        for group in groups.values():
            check_pair(exe, group, bank, expected)
    print(f"PASS {sum(map(len, groups.values()))} C records, {len(groups)} pairs, "
          f"{len(expected)} distinct 14-trees per pair")
    print("Assumes the verified 12 U bank. X, Y and D coverage is outside this check.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--cert", type=Path, required=True, help="parity certificate directory")
    parser.add_argument("--routes", type=Path, required=True, help="raw C records or mixed routes")
    args = parser.parse_args()
    check(args.cert.resolve(), args.routes.resolve())
