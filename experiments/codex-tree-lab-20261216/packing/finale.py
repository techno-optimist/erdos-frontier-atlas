"""Check H18 through the fifth pass. Run the odd-side proof separately."""
from argparse import ArgumentParser
from pathlib import Path
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
CERT = HERE.parents[2] / "certificates" / "erdos-743-parity"
PASS3 = ["crossing.txt", "continued.txt", "deeper.txt"]
PASS5 = PASS3 + ["harder.txt"]
PAIRS = 123867 * 19320


def bank(tmp, k, graphs):
    path = tmp / f"bank{k}.txt"
    with path.open("w", encoding="ascii") as out:
        for graph in graphs:
            print(*graph, file=out)
    return path


def replay(build, tmp, files):
    # All stars at order 16 are checked by the two-leaf / path proof.
    subprocess.run([sys.executable, "-IB", str(HERE / "leaves18.py")], check=True)
    verify = runpy.run_path(str(HERE / "destinations.py"))["verified"]
    upper, lower = verify(CERT, also=True)
    cmd = [str(build("finale", tmp, CERT)), str(bank(tmp, 14, upper)),
           str(bank(tmp, 12, lower)), *(str(HERE / file) for file in files)]
    result = subprocess.run(cmd, stdout=subprocess.PIPE, text=True, check=True)
    missing, stars = map(int, result.stdout.split())
    if not (0 <= missing <= PAIRS-123867 and 0 <= stars <= 123867):
        raise ValueError("invalid missing counts")
    print(f"{stars:,} remaining star requests covered by the separate star proof")
    return missing


def check(controls_only=False, third=False):
    build = runpy.run_path(str(HERE / "crossing.py"))["build"]
    with TemporaryDirectory() as name:
        tmp = Path(name)
        for src in ("crossing_controls", "finale_controls"):
            subprocess.run([str(build(src, tmp, CERT))], check=True)
        if controls_only:
            return
        missing = replay(build, tmp, PASS3 if third else PASS5)
        if missing != (11950 if third else 110):
            raise ValueError(f"incorrect missing count {missing}")
        print(f"PASS {PAIRS-missing:,} of {PAIRS:,} pairs, {missing:,} still open")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--controls-only", action="store_true")
    parser.add_argument("--third", action="store_true", help="stop after the third pass")
    args = parser.parse_args()
    check(args.controls_only, args.third)
