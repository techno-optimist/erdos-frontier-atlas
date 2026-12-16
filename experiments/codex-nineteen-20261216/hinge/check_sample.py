"""Check 378 upper partitions ending at separately verified universal graphs."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from pathlib import Path
from types import SimpleNamespace
import runpy
import subprocess


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("runner", type=Path)
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    read = runpy.run_path(str(here / "check_bundle.py"))["read"]
    partition = runpy.run_path(str(here / "verify_weave.py"))["partition"]
    names = ("hinge", "ten0", "nine", "break0")
    hosts = []
    for k, name in enumerate(names):
        data = read(here / (name + ".xz.txt"))
        graphs = [tuple(map(int, x.split()[1:])) for x in data if x.startswith(b"U ")]
        if len(graphs) != 1:
            raise ValueError("expected a single universal graph")
        hosts.append((k, SimpleNamespace(adj=graphs[0])))
    rows = []
    for row in read(here / "sample378.xz.txt"):
        i, j, k, letters = row.split()
        if len(letters) != 57 or any(x < 65 or x > 83 for x in letters):
            raise ValueError("malformed permutations")
        rows.append(b" ".join([i, j, k] + [str(x-65).encode() for x in letters]))
    payload = b"\n".join(rows) + b"\n"
    refs = subprocess.check_output([args.runner.resolve(), "--trees", "/dev/stdin"],
                                   input=payload).splitlines()
    if len(refs) != len(rows):
        raise ValueError("missing tree references")
    groups = defaultdict(set)
    details = Counter()
    for row, ref in zip(rows, refs):
        partition(row, ref, hosts, groups)
        _, _, k, *maps = map(int, row.split())
        if k == 0:
            h, red, blue = maps[:19], maps[19:38], maps[38:]
            anchors = [i for i in range(11) if h[i] >= 7]
            if len(anchors) != 4 or anchors[2] < 8:
                raise ValueError("unexpected anchors")
            r, b = list(map(int, ref.split()[:19])), list(map(int, ref.split()[19:]))
            i, j = h.index(4), h.index(6)
            a, z = r[red[i]] >> red[j] & 1, b[blue[i]] >> blue[j] & 1
            if a + z != 1:
                raise ValueError("missing edge not assigned to a tree")
            details["red" if a else "blue"] += 1
            details["diamond" if anchors[2] == 9 else "clique"] += 1
    if len(groups) != len(rows) or len(groups) != 378:
        raise ValueError("expected 378 distinct pairs")
    counts = Counter(names[k] for ids in groups.values() for k in ids)
    if details != {"red": 49, "blue": 62, "diamond": 109, "clique": 2}:
        raise ValueError("unexpected hinge incidences")
    print("Hinge", dict(details))
    print("PASS", len(groups), "upper partitions", dict(counts))


if __name__ == "__main__":
    main()
