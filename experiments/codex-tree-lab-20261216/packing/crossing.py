"""Verify the first two searches for rectangles in H18. Requires C++17 and Python 3.9+."""
from argparse import ArgumentParser
from pathlib import Path
import runpy
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
CERT = HERE.parents[2] / "certificates" / "erdos-743-parity"
ROWS, COLS = 123867, 19320
FIRST = (479322, 53100, 7683)
SECOND = (198852, 90338, 10745)


def build(src, tmp, cert):
    exe = tmp / src
    subprocess.run(["c++", "-std=c++17", "-O3", "-I", str(cert),
                    str(HERE / (src + ".cpp")), "-o", str(exe)], check=True)
    return exe


def checked_bank(tmp, cert):
    destinations = runpy.run_path(str(HERE / "destinations.py"))
    graphs = destinations["verified"](cert)
    bank = tmp / "checked.txt"
    with bank.open("w", encoding="ascii") as out:
        for adj in graphs:
            print(*adj, file=out)
    return bank


def check(cert, controls_only=False, second=False):
    with TemporaryDirectory() as name:
        tmp = Path(name)
        subprocess.run([str(build("crossing_controls", tmp, cert))], check=True)
        if controls_only:
            return
        bank = checked_bank(tmp, cert)
        exe = build("crossing", tmp, cert)
        files = [str(HERE / "crossing.txt")]
        if second:
            files.append(str(HERE / "continued.txt"))
        run = subprocess.run([str(exe), str(bank), *files],
                             stdout=subprocess.PIPE, text=True, check=True)
        observed = tuple(map(int, run.stdout.split()))
        if observed != (SECOND if second else FIRST):
            raise ValueError(f"unexpected coverage {observed}")
        missing, full_rows, full_columns = observed
        print(f"PASS {ROWS*COLS-missing:,} of {ROWS*COLS:,} pairs, "
              f"{full_rows:,} full rows, {full_columns:,} full columns")
        print(f"{missing:,} pairs left by this set of rectangles")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--cert", type=Path, default=CERT)
    parser.add_argument("--controls-only", action="store_true")
    parser.add_argument("--second", action="store_true",
                        help="also include the targeted two-tree splits")
    args = parser.parse_args()
    check(args.cert.resolve(), args.controls_only, args.second)
