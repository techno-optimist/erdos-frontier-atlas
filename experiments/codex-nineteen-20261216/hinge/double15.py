"""Replay additional upper placements for the double-star requests at 15."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import argparse
import base64
import lzma
import runpy
import subprocess

HERE = Path(__file__).resolve().parent
proof = runpy.run_path(str(HERE / "online.py"))
need = proof["need"]


def parse(raw):
    items = []
    for row in raw.splitlines():
        items.extend(proof["read_maps"](row).items())
    need(len(items) == len(set(items)), "repeated instruction")
    need(encode(sorted(items)) == raw, "noncanonical input")
    return items


def encode(items):
    return b"".join(f"{i} {j} ".encode() + word + b"\n" for (i, j), word in items)


def check(items, runner, exe, jobs, move=0, wide=False):
    request = b"".join(f"{i} {j}\n".encode() for (i, j), _ in items)
    response = subprocess.check_output([runner, "--trees", "/dev/stdin"], input=request)
    refs = response.splitlines()
    need(len(refs) == len(items), "wrong catalogue length")
    graphs = [proof["recover"](word, tuple(map(int, row.split())), move)
              for row, (_, word) in zip(refs, items)]
    types = sorted(set(graphs))

    def batch(rows):
        data = "".join(" ".join(map(str, g)) + "\n" for g in rows).encode()
        raw = subprocess.check_output([exe, HERE / "keys11.txt"] + (["--wide"] if wide else []), input=data)
        found = list(map(int, raw.split()))
        need(len(found) == len(rows) and all(0 <= k <= 126 and not k & 1 for k in found),
             "wrong double-star flags")
        return dict(zip(rows, found))

    scores = {}
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        for result in pool.map(batch, (types[i:i+500] for i in range(0, len(types), 500))):
            scores.update(result)
    print("Placements", len(items), "distinct graphs", len(scores), flush=True)
    return [scores[g] for g in graphs]


def report(coverage):
    print("Missing by number of leaves at the smaller hub",
          [sum(not x & (1 << k) for x in coverage.values()) for k in range(1, 7)])
    print("All six", sum(x == 126 for x in coverage.values()), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runner", type=Path, help="compiled weave_stream")
    parser.add_argument("test", type=Path, help="compiled double15")
    parser.add_argument("--jobs", type=int, default=1, choices=range(1, 33), metavar="N")
    args = parser.parse_args()
    raw = lzma.decompress(base64.b64decode((HERE / "online11.xz.txt").read_bytes()))
    need(sha256(raw).hexdigest() == "ab09e32414ed2c02d5925d3c20d82e0b2d8e6c7fd6499b3e93502e332af03be0",
         "different starting list")
    primary = parse(raw)
    coverage = {key: 0 for key, _ in primary}
    need(len(coverage) == 18599, "wrong number of pairs")
    extra = lzma.decompress(base64.b64decode((HERE / "double15.xz.txt").read_bytes()))
    print("Additional placement digest", sha256(extra).hexdigest(), flush=True)
    need(sha256(extra).hexdigest() == "c55429c7b9443d610c6af8b3b7fc0dd5f97143da7cd8fc5b8d910e25243baff3",
         "different additional list")
    added = parse(extra)
    need(not set(primary).intersection(added), "already counted")
    groups = [(0, False, primary), (0, False, added)]
    rest = (HERE / "finish15.txt").read_bytes().splitlines(keepends=True)
    count = 0
    for mode in ("S", "W"):
        for move in (0, 2, 3):
            rows = [r[4:] for r in rest if r.startswith(f"{mode} {move} ".encode())]
            if rows:
                groups.append((move, mode == "W", parse(b"".join(rows))))
                count += len(rows)
    need(count == len(rest) == 13, "malformed extra rows")
    for move, wide, group in groups:
        values = check(group, args.runner.resolve(), args.test.resolve(), args.jobs, move, wide)
        for ((i, j), word), flags in zip(group, values):
            need((i, j) in coverage, "unexpected pair")
            coverage[i, j] |= flags
        report(coverage)
    missing = sorted((key, 126 ^ v) for key, v in coverage.items() if v != 126)
    print("Remaining", missing)
    expected = [((60295, x), 64) for x in (17, 18, 21, 24, 28, 29)] + [((71227, 23730), 64)]
    need(missing == expected, "unexpected complement")
    print("PASS five splits, seven outstanding pairs for 7 and 6")


if __name__ == "__main__":
    main()
