"""Check three more 13-trees after either of the two 15-tree choices."""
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
    positions = []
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
        positions.append(rows)
        count += 1

    online["replay"](maps, runner, 5, collect)
    need(count == 2*len(maps), "wrong number of 15-tree branches")
    return positions


def verify(maps, runner, exe):
    pairs = list(maps)
    positions = gather(maps, runner)
    graphs = sorted(set(positions))
    raw = "".join(" ".join(map(str, (len(g), *g))) + "\n" for g in graphs).encode()
    result = subprocess.check_output([exe, HERE / "keys11.txt"], input=raw)
    values = list(map(int, result.splitlines()))
    need(len(values) == len(graphs) and all(0 <= x <= 3 for x in values), "bad counts")
    scores = dict(zip(graphs, values))
    result = {key: min(scores[g] for g in positions[2*i:2*i+2]) for i, key in enumerate(pairs)}
    print("Graphs", len(graphs), "scores", [sum(v == k for v in result.values()) for k in range(4)])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runner", type=Path, help="compiled weave_stream")
    parser.add_argument("extension", type=Path, help="compiled arms13")
    parser.add_argument("remaining", type=Path, help="exact complement from union.py")
    args = parser.parse_args()
    raw = lzma.decompress(base64.b64decode((HERE / "online11.xz.txt").read_bytes()))
    maps = online["read_maps"](raw)
    need(online["encode"](maps) == raw, "noncanonical input")
    pairs = b"".join(f"{i} {j}\n".encode() for i, j in sorted(maps))
    need(pairs == lzma.decompress(args.remaining.read_bytes()), "different complement")
    print("Placement digest", sha256(raw).hexdigest(), flush=True)
    print("Exact complement", len(maps), sha256(pairs).hexdigest(), flush=True)
    result = verify(maps, args.runner.resolve(), args.extension.resolve())
    need(all(v == 3 for v in result.values()), "missing continuation")
    print("PASS", len(result)*6, "additional opening pairs")


if __name__ == "__main__":
    main()
