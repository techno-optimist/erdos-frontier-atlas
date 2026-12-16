"""Verify all pairs of trees with maximum degree at most three."""
from collections import Counter
from math import comb
from pathlib import Path
import argparse
import importlib.util
import re
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


limited = load("limited", HERE / "check.py")
base = limited.base
single = load("single", HERE.parent / "singles.py")


def subcubic(n):
    """Count all free subcubic trees using rooted multisets."""
    planted = [0]*n
    # forests[v, k] counts multisets with v vertices, k components.
    forests = Counter({(0, 0): 1})
    for size in range(1, n):
        # The extra parent uses one of the three available edges.
        planted[size] = sum(forests[size-1, k] for k in range(3))
        for (v, k), count in list(forests.items()):
            for z in range(1, min(3-k, (n-1-v)//size)+1):
                forests[v+z*size, k+z] += count * comb(planted[size]+z-1, z)
    rooted = sum(forests[n-1, k] for k in range(4))
    directed = sum(planted[i]*planted[n-i] for i in range(1, n))
    symmetric = 0 if n % 2 else planted[n//2]
    if (directed-symmetric) % 2:
        raise ValueError("edge count")
    return rooted - (directed-symmetric)//2


def reports(tmp, bank, seeds, workers, family="subcubic", dimensions=None):
    rows, cols = dimensions or (subcubic(19), subcubic(17))
    print("Count by multisets", rows, cols, rows*cols, flush=True)
    make = [limited.compile_program(tmp, "generate"), bank, family, str(workers)]
    read = [limited.compile_program(tmp, "verify"), bank, family, str(rows), str(cols)]
    translator = base.compile_program(tmp, "ranks")
    # Product streams pass only through the pipe. Keep the short reports.
    paths = [tmp / "first.log", tmp / "second.log"]
    with paths[0].open("wb") as a, paths[1].open("wb") as b:
        with subprocess.Popen(make, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              stderr=a) as first:
            with subprocess.Popen(read, stdin=first.stdout, stderr=b) as second:
                first.stdout.close()
                try:
                    with first.stdin as pipe:
                        pipe.write(seeds)
                except BrokenPipeError:
                    pass
                codes = first.wait(), second.wait()
    parts = [p.read_bytes().partition(b"GAPS\n") for p in paths]
    texts = [head.decode("ascii") for head, _, _ in parts]
    print(*texts, end="")
    if codes != (0, 0) or not all(marker for _, marker, _ in parts):
        raise RuntimeError(f"{family} proof stream failed")
    if f"dimensions {rows} {cols}\n" not in texts[0]:
        raise ValueError("catalogue sizes disagree")
    counts = [re.findall(r"products (\d+) outer (\d+) inner (\d+)", s) for s in texts]
    if counts[0] != counts[1] or len(counts[0]) != 1:
        raise ValueError("inconsistent injection counts")
    missing = int(re.search(r"missing (\d+)", texts[0])[1])
    if f"certified pairs {rows*cols-missing}\n" not in texts[1]:
        raise ValueError("inconsistent count")
    return set(base.compare_reports([p[2] for p in parts], translator, base.TOTAL-missing))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--threads", type=int, choices=range(1, 65), default=2, metavar="N")
    parser.add_argument("--products-only", action="store_true",
                        help="assume the lower certificate for the 505 destinations")
    args = parser.parse_args()
    bank = base.DESTINATIONS / "bank505.txt"
    base.confirm_bank(bank)
    if not args.products_only:
        base.verify_lower(bank)
    seeds = base.read_words("limited/subcubic.xz.txt", 49754, "4314597672d344802a2595ad1a441a474e2becfc3df7a1149245e8150cdb7db1")
    with tempfile.TemporaryDirectory() as path:
        tmp = Path(path)
        holes = reports(tmp, bank, seeds, args.threads)
        runner = single.compile_runner(tmp)
        print("Before single placements", len(holes), flush=True)
        holes -= single.single(runner)
        print("Remaining after single placements", len(holes), flush=True)
        holes -= single.bundle(runner, "subcubic", 15)
        if holes:
            raise RuntimeError(f"unresolved pairs {len(holes)} including {sorted(holes)[:5]}")
    base.confirm_bank(bank)
    print(f"PASS all {subcubic(19)*subcubic(17):,} subcubic pairs")
