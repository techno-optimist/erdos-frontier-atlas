"""Cross-check the tree catalogues, continuation rule and direct splits."""
from collections import Counter
import hashlib
from itertools import combinations
import json
from math import prod
from pathlib import Path
import random
import subprocess
import sys
from tempfile import TemporaryDirectory
if not __debug__:
    raise RuntimeError('Run without optimization to retain the assertions')
main = Path(__file__).resolve().parents[3] / 'certificates' / 'erdos-743-parity'
sys.path.insert(0, str(main))
import stream
rng = random.Random(87)

def inventory(src):
    """Compare the C++ leaf extension catalogue with centroids and counting recurrences."""
    (rooted, shapes) = stream.catalogue(18)
    r = [0, 1]
    free = [0, 1]
    for n in range(2, 19):
        a = sum((r[n - j] * sum((d * r[d] for d in range(1, j + 1) if j % d == 0)) for j in range(1, n)))
        assert a % (n - 1) == 0
        r.append(a // (n - 1))
        b = sum((r[i] * r[n - i] for i in range(1, n))) - (0 if n % 2 else r[n // 2])
        assert b % 2 == 0
        free.append(r[n] - b // 2)
        assert sorted(shapes[n].values()) == list(range(free[n]))
        covered = set()
        for _ in range(free[n]):
            row = next(src)
            adj = [0] * 25
            p = rng.sample(range(25), n)
            assert len(row.split()) == n - 1
            for (j, i) in enumerate(map(int, row.split()), 1):
                assert 0 <= i < j
                adj[p[j]] |= 1 << p[i]
                adj[p[i]] |= 1 << p[j]
            k = stream.tree_shape(adj, n, rooted, shapes)
            assert k not in covered
            covered.add(k)
        assert len(covered) == free[n]
        h = stream.half(n)
        m = stream.half(n - 1)
        assert all(((h[u] >> v & 1) + int(u * v > 0 and m[n - 1 - u] >> n - 1 - v & 1) == 1 for (u, v) in combinations(range(n), 2)))
        if n >= 3:
            assert [i for i in range(n) if bin(h[i]).count('1') == n - 1] == [0]
        if n >= 4:
            assert stream.half(n - 2) == tuple((h[i] >> 1 for i in range(1, n - 1)))
        print(n, free[n], prod(free[2:n + 1]))
    assert next(src, None) is None
    assert sum(r[1:10]) == len(rooted)
    for (filename, n) in [('receipt.json', 16), ('odd17.json', 17)]:
        data = json.loads((main / filename).read_text())
        for (name, h) in data['inputs'].items():
            assert hashlib.sha256((main / name).read_bytes()).hexdigest() == h
        assert data['tree_counts'] == free[2:n + 1]
        if n == 16:
            assert data['shape_sequences'] == prod(free[2:17])
        else:
            assert data['odd_sequences'] == prod(free[3:18:2])
            assert data['pairs'] == free[17] * free[15]

def automata():
    """Enumerate all continuations literally for small random block systems."""
    count = 0
    for trial in range(150):
        blocks = []
        words = []
        alphabet = [[], []] + [range(rng.randint(1, 4)) for _ in range(10)]
        language = stream.Language(blocks, alphabet)
        levels = []
        full = []
        for (k, row) in enumerate(alphabet):
            idx = range(len(blocks), len(blocks) + (1 if k < 2 else 5))
            levels.append(idx)
            full.append({()} if k < 2 else {(a,) + w for a in row for w in full[k - 2]})
            p = rng.choice([0, 0.15, 0.25, 0.4, 0.7, 1])
            for _ in idx:
                b = stream.Block(0, [])
                b.k = k
                actual = set() if k >= 2 else {()}
                for a in row:
                    for j in levels[k - 2]:
                        if rng.random() < p:
                            b.add(a, j)
                            actual.update(((a,) + w for w in words[j]))
                b.close(language)
                blocks.append(b)
                words.append(actual)
            for mask in range(1 << len(idx)):
                s = tuple((j for (u, j) in enumerate(idx) if mask >> u & 1))
                assert language.accepts(k, s) == (set().union(*(words[j] for j in s)) == full[k])
                count += 1
        language.union.cache_clear()
    print(count, 'subset-language comparisons')

def split():
    """Root each tree at every possible vertex and compare strings."""
    lower = []
    for f in ['hosts15.txt', 'extra17.txt']:
        for row in (main / f).read_text().splitlines():
            if row.startswith('13 '):
                masks = list(map(int, row.partition(':')[0].split()[2:]))
                labels = sorted(range(len(masks)), key=lambda i: -bin(masks[i]).count('1'))
                edges = frozenset(((u, v) for (u, v) in combinations(range(len(labels)), 2) if masks[labels[u]] >> labels[v] & 1))
                assert len(edges) == 42
                if f == 'extra17.txt' or edges not in lower:
                    lower.append(edges)
    assert len(lower) == 1209

    def key(edges, n):
        verts = set().union(*edges)
        assert len(edges) == n - 1 and len(verts) == n
        nbr = {u: [] for u in verts}
        for (u, v) in edges:
            nbr[u].append(v)
            nbr[v].append(u)
        seen = set()

        def walk(u, parent=None):
            assert u not in seen
            seen.add(u)
            return '(' + ''.join(sorted((walk(v, u) for v in nbr[u] if v != parent))) + ')'
        candidates = []
        for root in verts:
            seen.clear()
            candidates.append(walk(root))
            assert len(seen) == n
        return min(candidates)
    h = {(i, j) for (i, j) in combinations(range(17), 2) if i + j < 17}
    pairs = {}
    for row in (main / 'splits.txt').read_text().splitlines():
        (z, a, *bits) = row.split()
        lower_edges = lower[int(z)]
        image = [int(c, 36) for c in a]
        assert len(set(image)) == len(image) == max((max(e) for e in lower_edges)) + 1
        Z = {tuple(sorted((image[u], image[v]))) for (u, v) in lower_edges}
        R = {(i, j) for (i, j) in combinations(range(17), 2) if int(bits[i]) >> j & 1}
        assert R | Z <= h and (not R & Z)
        B = h - Z - R
        pairs.setdefault((key(R, 17), key(B, 15)), set()).add(int(z))
    assert len(pairs) == 3078 and sum(map(len, pairs.values())) == 3269
    print('D: pair count', len(pairs), 'distinct triples', sum(map(len, pairs.values())), 'target multiplicities', Counter(map(len, pairs.values())))


# The tree generator labels each new leaf last, so its parent is its
# least numbered neighbor. The Python comparison scatters the labels.
SOURCE = r"""
#include "trees.hpp"

int main() {
    Catalogue db(18);
    for (int k = 2; k <= 18; ++k)
        for (const auto& tree : db.tree[k])
            for (int i = 1; i < k; ++i)
                cout << first(tree.a[i]) << (i + 1 == k ? '\n' : ' ');
}
"""


if __name__ == "__main__":
    with TemporaryDirectory() as directory:
        src = Path(directory) / "print.cpp"
        src.write_text(SOURCE, encoding="utf-8")
        exe = src.with_suffix("")
        subprocess.run(["c++", "-std=c++17", "-O2", "-I", str(main),
                        str(src), "-o", str(exe)], check=True)
        with subprocess.Popen([str(exe)], stdout=subprocess.PIPE, text=True) as proc:
            inventory(proc.stdout)
            assert proc.wait() == 0
    automata()
    split()
