"""Run the Trees, twice page checks or the separate finite packing proof."""
from argparse import ArgumentParser
from pathlib import Path
from subprocess import run
import sys
from time import monotonic

HERE = Path(__file__).resolve().parent
PAGES = (
    "index_check.js",
    "mean/switches_check.js",
    "edge/shape_check.py",
    "packing/probes/pivot_check.js",
    "packing/fifteen_check.js",
    "packing/seventeen_check.js",
    "packing/eighteen_check.js --joint",
    "packing/paths_check.js",
    "packing/swap_check.js",
    "packing/probes/leaf_check.js",
    "witness/stride.py --check-page",
)
PROOF = (
    "../../certificates/erdos-743-parity/verify.py --through-18",
    "packing/branches19.py",
    "packing/arms.py",
    "packing/shift19.py",
)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("suite", choices=["pages", "proof", "all"], default="pages", nargs="?")
    parser.add_argument("--list", action="store_true", help="show commands without executing them")
    args = parser.parse_args()
    suite = {"pages": PAGES, "proof": PROOF, "all": PAGES + PROOF}[args.suite]
    for i, task in enumerate(suite, 1):
        file, *flags = task.split()
        js = file.endswith(".js")
        print(f"\n[{i}/{len(suite)}]", "node" if js else "python3 -IB", task, flush=True)
        if args.list:
            continue
        start = monotonic()
        exe = ["node"] if js else [sys.executable, "-IB"]
        result = run([*exe, file, *flags], cwd=HERE)
        if result.returncode:
            sys.exit(f"Failed {file} (exit {result.returncode})")
        print(f"Passed in {monotonic()-start:.1f} seconds", flush=True)
    if not args.list:
        print("PASS", args.suite, len(suite), "checks")


if __name__ == "__main__":
    main()
