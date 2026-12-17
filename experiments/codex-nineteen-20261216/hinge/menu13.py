"""Compute the common 13-tree menu after either of the two 15-tree choices."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import argparse
import base64
import lzma
import runpy
import subprocess

HERE = Path(__file__).resolve().parent
online = runpy.run_path(str(HERE / "online.py"))
need = online["need"]


def gather(maps, runner):
    positions = set()
    count = 0

    def collect(edges, centers, low):
        nonlocal count
        graph = [0]*19
        for x, y in edges:
            graph[x] |= 1 << y
            graph[y] |= 1 << x
        order = centers + sorted((x for x in low if graph[x]), key=graph.__getitem__)
        need(all(x in order and y in order for x, y in edges), "lost edge")
        rows = tuple(sum(((graph[i] >> j) & 1) << k for k, j in enumerate(order)) for i in order)
        positions.add(rows)
        count += 1

    online["replay"](maps, runner, 5, collect)
    need(count == 2*len(maps), "wrong number of 15-tree branches")
    print("Distinct labeled positions", len(positions), "from", count, "branches", flush=True)
    return sorted(positions)


def compute(positions, exe, jobs):
    def batch(graphs):
        raw = "".join(" ".join(map(str, (len(g), *g))) + "\n" for g in graphs).encode()
        result = subprocess.check_output([exe, HERE / "keys11.txt"], input=raw)
        rows = [tuple(map(int, line.split())) for line in result.splitlines()]
        need(len(rows) == 1301 and len({r[3] for r in rows}) == 1301, "bad catalogue")
        need(all(len(r) == 17 and 0 <= r[0] <= len(graphs) for r in rows), "bad count")
        yes = {r[1:] for r in rows if r[0] == len(graphs)}
        return {r[1:] for r in rows}, yes

    step = 250
    groups = [positions[k:k+step] for k in range(0, len(positions), step)]
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        catalogue = None
        for i, (trees, here) in enumerate(pool.map(batch, groups), start=1):
            if catalogue is None:
                catalogue = trees
                common = trees.copy()
            need(trees == catalogue, "different catalogues")
            common.intersection_update(here)
            if i % 8 == 0:
                print("Checked", min(i*step, len(positions)), "common", len(common), flush=True)
    need(any(t[0] == 12 for t in common) and any(t[0] == 2 for t in common), "missing star or path")
    print(len(common), "common out of", len(catalogue))
    for leaves in range(2, 13):
        print(leaves, "leaves", sum(t[0] == leaves for t in common),
              "of", sum(t[0] == leaves for t in catalogue))
    return "".join(" ".join(map(str, t)) + "\n" for t in sorted(common)).encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runner", type=Path, help="compiled weave_stream")
    parser.add_argument("extension", type=Path, help="compiled extend13")
    parser.add_argument("--jobs", type=int, default=1, choices=range(1, 33), metavar="N")
    parser.add_argument("--write", type=Path, help="use a fresh output file instead of comparing")
    args = parser.parse_args()
    raw = lzma.decompress(base64.b64decode((HERE / "online11.xz.txt").read_bytes()))
    maps = online["read_maps"](raw)
    need(online["encode"](maps) == raw, "noncanonical input")
    print("Placement digest", sha256(raw).hexdigest(), flush=True)
    positions = gather(maps, args.runner.resolve())
    result = compute(positions, args.extension.resolve(), args.jobs)
    print("Menu digest", sha256(result).hexdigest())
    if args.write:
        with args.write.open("xb") as f:
            f.write(result)
    else:
        need(result == (HERE / "menu13.txt").read_bytes(), "different menu")


if __name__ == "__main__":
    main()
