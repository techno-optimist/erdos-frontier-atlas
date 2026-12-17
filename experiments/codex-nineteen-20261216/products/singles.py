"""Replay individual upper placements and the separate continuation proofs."""
from pathlib import Path
import argparse
import importlib.util
import os
import re
import shlex
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
HINGE = HERE.parent / "hinge"
SPEC = importlib.util.spec_from_file_location("height", HERE.parent / "radial" / "check.py")
height = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(height)
parity = height.upper.PARITY


def compile_runner(path):
    exe = path / "weave"
    compiler = shlex.split(os.environ.get("CXX", "c++"))
    subprocess.run([*compiler, "-O3", "-std=c++17", "-I", parity,
                    HINGE / "weave_stream.cpp", "-o", exe], check=True)
    return exe


def tree(masks, n):
    """The requested catalogue tree, rooted at vertex zero for comparison."""
    seen = set()

    def branches(i, parent):
        if i >= n or i in seen:
            raise ValueError("wrong catalogue tree")
        seen.add(i)
        return tuple(sorted("(" + "".join(branches(j, i)) + ")"
                            for j in range(19) if masks[i] >> j & 1 and j != parent))

    value = branches(0, -1)
    if len(seen) != n or any(masks[n:]):
        raise ValueError("wrong size")
    return value


def single(exe):
    path = HERE / "singles.txt"
    rows = path.read_text().splitlines()
    masks = subprocess.check_output([exe, "--trees", path], text=True).splitlines()
    if len(masks) != len(rows):
        raise ValueError("missing tree data")
    red, blue = {}, {}
    for row, line in zip(rows, masks):
        r, b, _, _ = row.split()
        numbers = list(map(int, line.split()))
        if len(numbers) != 38 or any(str(int(x)) != x for x in (r, b)):
            raise ValueError("bad identification")
        red[r] = tree(numbers[:19], 19)
        blue[b] = tree(numbers[19:], 17)
    pairs = height.direct(rows, height.destinations(), red, blue)
    result = {(int(r), int(b)) for r, b in pairs}
    if len(result) != 452:
        raise ValueError("wrong count")
    print("PASS single placements", len(result), flush=True)
    return result


def bundle(exe, name, count):
    # Read only the pairs the continuation verifier actually returned.
    cmd = [sys.executable, "-IB", HINGE / "check_bundle.py", exe, parity,
           HERE.parent / "destinations", HINGE / (name + ".xz.txt")]
    data = subprocess.check_output(cmd, text=True)
    pairs = [tuple(map(int, line.split())) for line in data.splitlines()
             if re.fullmatch(r"[0-9]+ [0-9]+", line)]
    if len(pairs) != count or len(set(pairs)) != count:
        raise ValueError("unexpected continuation list")
    print("PASS", name, len(pairs), flush=True)
    return set(pairs)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--subcubic", action="store_true",
                        help="include the 15 adaptive pairs of maximum degree three")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as path:
        runner = compile_runner(Path(path))
        completed = single(runner)
        if args.subcubic:
            completed.update(bundle(runner, "subcubic", 15))
        print(len(completed), "distinct pairs checked")
