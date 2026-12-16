"""Replay a further 987 destinations, separate from the K18 certificate."""
from collections import Counter
from pathlib import Path
import runpy
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
CERT = HERE.parents[2] / "certificates" / "erdos-743-parity"


def verify():
    key = runpy.run_path(str(HERE / "destinations.py"))["key"]
    verifier = runpy.run_path(str(CERT / "stream.py"))
    roots, catalogue = verifier["catalogue"](16)
    inputs = [CERT / "hosts15.txt", CERT / "extra16.txt",
              HERE / "destinations.txt", HERE / "bonus.txt"]
    with TemporaryDirectory() as tmp:
        exe = Path(tmp) / "moves"
        subprocess.run(["c++", "-O3", "-std=c++17", str(CERT / "replay.cpp"),
                        "-o", str(exe)], check=True)
        with subprocess.Popen([str(exe), "16", *map(str, inputs), "--emit"],
                              stdout=subprocess.PIPE) as proc:
            blocks, moves, lang = verifier["parse"](proc.stdout, 16, roots, catalogue)
        if proc.returncode:
            raise RuntimeError("placement search failed")
    graphs = [b.adj for j, b in enumerate(blocks) if b.k == 14 and lang.accepts(14, (j,))]
    if Counter(map(len, graphs)) != {14: 40, 15: 775, 16: 1092}:
        raise ValueError("unexpected order distribution")
    if len({key(g) for g in graphs}) != 1907 or graphs[0] != verifier["half"](14):
        raise ValueError("unexpected isomorphism classes")
    extra = [tuple(map(int, row.partition(":")[0].split()[2:]))
             for row in inputs[-1].read_text(encoding="ascii").splitlines()
             if row.startswith("14 U ")]
    if len(extra) != 987 or any(len(g) != 16 for g in extra) or graphs[920:] != extra:
        raise ValueError("additional list and accepted graphs disagree")
    print(f"PASS {len(blocks)} blocks, {moves} moves, {len(graphs)} destinations, "
          f"{len(extra)} additional 16-vertex graphs")


if __name__ == "__main__":
    verify()
