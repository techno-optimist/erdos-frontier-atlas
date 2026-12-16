"""Verify a complete family of pairs with at most four or five leaves per tree."""
from collections import Counter
from math import comb
from pathlib import Path
import importlib.util
import re
import subprocess
import os
import shlex
import argparse
import tempfile

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("products", HERE.parent / "check.py")
base = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(base)


def catalogue(n):
    """Count unrooted trees by leaves without enumerating their shapes."""
    # A planted root has a parent outside its tree. It counts as
    # a leaf exactly when its own set of children is empty.
    planted = [Counter() for _ in range(n+1)]
    forests = Counter({(0, 0): 1})
    for size in range(1, n+1):
        if size == 1:
            planted[size][1] = 1
        else:
            for (vertices, leaves), count in forests.items():
                if vertices == size-1:
                    planted[size][leaves] = count
        for leaves, kinds in planted[size].items():
            for (v, l), count in list(forests.items()):
                for m in range(1, (n-1-v)//size+1):
                    forests[v+m*size, l+m*leaves] += count * comb(kinds+m-1, m)

    # A vertex root has no parent. Exactly one child now makes it a leaf.
    rooted = planted[n].copy()
    for leaves, count in planted[n-1].items():
        rooted[leaves] -= count
        rooted[leaves+1] += count
    # The difference between oriented and unoriented edge roots
    # is one copy of each unordered pair of unequal planted trees.
    pairs = Counter()
    for i in range(1, n):
        for a, x in planted[i].items():
            for b, y in planted[n-i].items():
                pairs[a+b] += x*y
    if n % 2 == 0:
        for a, x in planted[n//2].items():
            pairs[2*a] -= x
    for leaves, count in pairs.items():
        if count < 0 or count % 2:
            raise ValueError("wrong rooted-pair count")
        rooted[leaves] -= count//2
    if min(rooted.values()) < 0:
        raise ValueError("negative coefficient")
    return +rooted


def counts(bound):
    sizes = []
    for n, total in ((19, 317955), (17, 48629)):
        by_leaves = catalogue(n)
        if sum(by_leaves.values()) != total:
            raise ValueError("wrong full catalogue size")
        sizes.append(sum(by_leaves[i] for i in range(2, bound+1)))
    return sizes


def compile_program(tmp, name):
    exe = tmp / name
    compiler = shlex.split(os.environ.get("CXX", "c++"))
    subprocess.run([*compiler, "-std=c++17", "-O3", "-pthread",
                    HERE / (name+".cpp"), "-o", exe], check=True)
    return exe


def controls(make, read, seeds):
    """The first word gives a valid but incomplete H product."""
    first = seeds.read_bytes().splitlines()[0]
    bad = subprocess.run(make, input=first[:-1]+b"\n", capture_output=True)
    if bad.returncode != 1 or b"wrong seed length" not in bad.stderr:
        raise RuntimeError("accepted damaged seed")
    short = subprocess.run(make, input=first+b"\n", capture_output=True)
    data = short.stdout
    if (short.returncode != 1 or b"not all pairs were covered" not in short.stderr or
            not data.startswith(b"N19v1\nHA") or not data.endswith(b".!")):
        raise RuntimeError("unexpected first product")
    for payload, message in (
            (data, b"incomplete family"),
            (data[:-1], b"truncated proof stream"),
            (data+b"!", b"trailing data"),
            (data[:9]+data[8:9]+data[10:], b"bad injection")):
        test = subprocess.run(read, input=payload, capture_output=True)
        if test.returncode != 1 or message not in test.stderr:
            raise RuntimeError(f"wrong response to damaged stream {message!r}")
    print("PASS rejection tests", flush=True)


def run(tmp, bank, bound, seeds, threads):
    rows, columns = counts(bound)
    print(f"Independent count at most {bound} leaves, {rows} by {columns}", flush=True)
    paths = [tmp / "first.log", tmp / "second.log"]
    make = [compile_program(tmp, "generate"), bank, str(bound), str(threads)]
    read = [compile_program(tmp, "verify"), bank, str(bound), str(rows), str(columns)]
    controls(make, read, seeds)
    with seeds.open("rb") as f, paths[0].open("wb") as a, paths[1].open("wb") as b:
        with subprocess.Popen(make, cwd=HERE, stdin=f, stdout=subprocess.PIPE, stderr=a) as producer:
            with subprocess.Popen(read, stdin=producer.stdout, stderr=b) as receiver:
                producer.stdout.close()
                rc2 = receiver.wait()
                rc1 = producer.wait()
    logs = [p.read_text() for p in paths]
    print(*logs, sep="", end="")
    if rc1 or rc2:
        raise RuntimeError("section check failed")
    if f"dimensions {rows} {columns}\n" not in logs[0]:
        raise ValueError("catalogue sizes disagree")
    receipts = [re.findall(r"products (\d+) outer (\d+) inner (\d+)", t) for t in logs]
    if len(receipts[0]) != 1 or receipts[0] != receipts[1]:
        raise ValueError("inconsistent injection counts")
    if f"certified pairs {rows*columns}\n" not in logs[1]:
        raise ValueError("wrong pair count")
    print(f"PASS {rows*columns:,} pairs")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--threads", type=int, default=2, choices=range(1, 65), metavar="N")
    parser.add_argument("--products-only", action="store_true",
                        help="assume the lower proofs including all 505 destinations")
    parser.add_argument("--five", action="store_true", help="allow five leaves per tree")
    args = parser.parse_args()
    bank = base.DESTINATIONS / "bank505.txt"
    base.confirm_bank(bank)
    if not args.products_only:
        base.verify_lower(bank)
    with tempfile.TemporaryDirectory() as path:
        bound, seeds = (5, "five.txt") if args.five else (4, "four.txt")
        run(Path(path), bank, bound, HERE / seeds, args.threads)
    base.confirm_bank(bank)
