"""Verify the 49-edge graphs used below the two top even orders.

The C++ search supplies actual injections through a pipe. Only graphs
accepted by the independent Python language check leave this function.
"""
from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
import runpy
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
CERT = HERE.parents[2] / "certificates" / "erdos-743-parity"


def key(graph):
    """The clique is ordered by degree. Sort the other neighborhoods."""
    if [bin(m).count("1") for m in graph[:7]] != list(range(13, 6, -1)):
        raise ValueError("unexpected clique degrees")
    if any((m & 127) != 127 - (1 << i) for i, m in enumerate(graph[:7])):
        raise ValueError("expected a seven-vertex clique")
    if any(m >= 128 for m in graph[7:]):
        raise ValueError("expected an independent complement")
    return tuple(sorted(graph[7:]))


def verified(cert=CERT, extension=HERE / "destinations.txt", also=False):
    checker = runpy.run_path(str(cert / "stream.py"))
    roots, shapes = checker["catalogue"](16)
    with TemporaryDirectory() as tmp:
        exe = Path(tmp) / "enumerate"
        subprocess.run(["c++", "-std=c++17", "-O3", str(cert / "replay.cpp"),
                        "-o", str(exe)], check=True)
        args = [str(exe), "16", str(cert / "hosts15.txt"),
                str(cert / "extra16.txt"), str(extension), "--emit"]
        with subprocess.Popen(args, stdout=subprocess.PIPE) as proc:
            blocks, moves, language = checker["parse"](proc.stdout, 16, roots, shapes)
        if proc.returncode:
            raise RuntimeError("lower placement search failed")
    graphs = [b.adj for j, b in enumerate(blocks)
              if b.k == 14 and language.accepts(14, (j,))]
    if Counter(map(len, graphs)) != {14: 40, 15: 775, 16: 105}:
        raise ValueError("unexpected counts by order")
    if len({key(g) for g in graphs}) != 920:
        raise ValueError("unexpected inventory at order 14")
    if graphs[0] != checker["half"](14):
        raise ValueError("missing H14")
    print(f"PASS {len(blocks)} blocks, {moves} moves, {len(graphs)} destinations",
          flush=True)
    if not also:
        return graphs

    # C records use the explicit U rows in file order. Check the graphs
    # themselves against the accepted block list, ignoring the label U.
    lower = []
    for line in (cert / "extra16.txt").read_text(encoding="ascii").splitlines():
        row = line.partition(":")[0].split()
        if row[:2] == ["12", "U"]:
            lower.append(tuple(map(int, row[2:])))
    accepted = {b.adj for j, b in enumerate(blocks)
                if b.k == 12 and language.accepts(12, (j,))}
    if len(lower) != 4432 or len(set(lower)) != len(lower) or set(lower) - accepted:
        raise ValueError("unverified order-12 child")
    print(f"PASS {len(lower)} order-12 children", flush=True)
    return graphs, lower


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--cert", type=Path, default=CERT,
                        help="directory of the parity certificate")
    verified(parser.parse_args().cert.resolve())
