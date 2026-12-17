"""Derive all bin sizes and one real remaining pair per nonempty bin."""
from collections import Counter
from pathlib import Path
from hashlib import sha256
import argparse
import json
import lzma
import runpy
import tempfile

HERE = Path(__file__).resolve().parent
union = runpy.run_path(str(HERE.parent / "union.py"))
require = union["require"]


def measure(parts, catalog, parent):
    children = [catalog[i] for i in parts]
    degree = max([len(children) + parent] + [t[0] for t in children])
    leaves = sum(t[1] for t in children) or 1
    top = sorted([t[3] + 1 for t in children] + [0, 0])[-2:]
    diameter = max([sum(top)] + [t[2] for t in children])
    return degree, leaves, diameter, top[-1]


def compute(rows, translator):
    require(rows == sorted(set(rows)) and rows, "expected a nonempty ordered set")
    ranks = union["translate"](translator, rows)
    helpers = runpy.run_path(str(union["PARITY"] / "stream.py"))
    rooted, shapes = helpers["catalogue"](19)
    planted = []
    for key, i in rooted.items():
        require(len(planted) == i, "root enumeration")
        planted.append(measure(key, planted, 1))
    branches = list(rooted)
    axes, trees = [], []
    for idx, n in enumerate((19, 17)):
        lookup = {row[idx]: rank[idx] for row, rank in zip(rows, ranks)}
        require(len(lookup) == len(set(lookup.values())), "catalogue mismatch")
        seen = Counter(row[idx] for row in rows)
        coords = [measure(forest, planted, 0)[:3] for forest in shapes[n]]
        require(len(coords) == (317955 if n == 19 else 48629), "inventory")
        free = list(shapes[n])
        axes.append([dict(sorted(Counter(c[k] for c in coords).items())) for k in range(3)])
        trees.append({i: (coords[r], free[r], seen[i]) for i, r in lookup.items()})

    codes = [{}, {}]
    panels = []
    for m in range(3):
        counts = Counter()
        best = {}
        for i, j in rows:
            a, b = trees[0][i], trees[1][j]
            key = a[0][m], b[0][m]
            counts[key] += 1
            score = (a[2]*b[2], -i, -j)
            if key not in best or score > best[key]:
                best[key] = score
        panel = []
        for (x, y), num in sorted(counts.items()):
            require(num <= axes[0][m][x]*axes[1][m][y], "bin overflow")
            _, i, j = best[x, y]
            panel.append([x, y, num, -i, -j])
            for idx, t in enumerate((-i, -j)):
                if t not in codes[idx]:
                    _, forest, count = trees[idx][t]
                    graph = union["graph"](forest, branches, 19-2*idx)
                    code = union["inspect"](graph)[0]
                    codes[idx][t] = (code, count)
        require(sum(r[2] for r in panel) == len(rows), "bin totals")
        panels.append(panel)
    return dict(size=len(rows), distinct=[len(t) for t in trees],
                digest=sha256(union["sparse"]["encode"](rows)).hexdigest(),
                axes=axes, codes=codes, panels=panels)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = lzma.decompress(args.file.read_bytes())
    rows = [tuple(map(int, line.split())) for line in data.splitlines()]
    with tempfile.TemporaryDirectory() as tmp:
        translator = union["base"].compile_program(Path(tmp), "ranks")
        output = compute(rows, translator)
    name = HERE / "data.js"
    source = "const frontier = " + json.dumps(output, separators=(",", ":")) + ";\n"
    if args.check:
        require(name.read_bytes() == source.encode("ascii"), "data differs")
    else:
        name.write_bytes(source.encode("ascii"))
    print(output["digest"], output["size"], [len(p) for p in output["panels"]])
