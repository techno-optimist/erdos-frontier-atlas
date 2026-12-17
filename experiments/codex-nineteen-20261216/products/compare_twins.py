"""Compare the two-copy proof with the remaining product pairs."""
from pathlib import Path
import argparse
import lzma
import runpy
import tempfile

HERE = Path(__file__).resolve().parent
union = runpy.run_path(str(HERE / "union.py"))
twins = runpy.run_path(str(HERE.parent / "fusion" / "twins.py"))
require = union["require"]


def overlap(rows, ranks):
    catalog = runpy.run_path(str(union["PARITY"] / "stream.py"))
    rooted, shapes = catalog["catalogue"](19)
    branches = list(rooted)
    keys = {}
    for m, n in enumerate((19, 17)):
        free = list(shapes[n])
        for index in {p[m] for p in ranks}:
            g = union["graph"](free[index], branches, n)
            edges = [(u, v) for u in range(n) for v in g[u] if v < u]
            keys[n, index] = twins["free_code"](edges, n)[0]
    # These codes have exactly 2n binary digits including the first one.
    target = {(keys[19, r] << 34) | keys[17, b]: row for row, (r, b) in zip(rows, ranks)}
    require(len(target) == len(rows), "duplicate pair")
    seen = set()
    for parent in twins["rooted_nine"]():
        tested = set()
        for root, selection in twins["markings"](parent):
            tag = twins["decoration"](parent, root, selection)
            if tag not in tested:
                tested.add(tag)
                code, _ = twins["build"](parent, root, selection)
                seen.add(code)
    require(len(seen) == 334716, "two-copy count")
    return sorted(target[key] for key in target.keys() & seen)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("remaining", type=Path)
    args = parser.parse_args()
    data = lzma.decompress(args.remaining.read_bytes())
    pairs = [tuple(map(int, row.split())) for row in data.splitlines()]
    with tempfile.TemporaryDirectory() as tmp:
        exe = union["base"].compile_program(Path(tmp), "ranks")
        common = overlap(pairs, union["translate"](exe, pairs))
    print("Input pairs", len(pairs), "two-copy pairs 334716", "overlap", len(common))
    for a, b in common:
        print(a, b)
