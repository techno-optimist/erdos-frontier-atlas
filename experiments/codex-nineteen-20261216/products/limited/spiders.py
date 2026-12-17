"""Check all pairs of spiders, including the path and seven high-degree columns."""
from pathlib import Path
import argparse
import runpy
import tempfile

HERE = Path(__file__).resolve().parent
shared = runpy.run_path(str(HERE / "subcubic.py"))
base, single = shared["base"], shared["single"]


def inventory(n):
    # One path (one part) or a multiset of at least three leg lengths.
    counts = [[0]*n for _ in range(n)]
    counts[0][0] = 1
    for size in range(1, n):
        for total in range(size, n):
            for parts in range(1, total+1):
                counts[total][parts] += counts[total-size][parts-1]
    counts[-1][2] = 0
    return sum(counts[-1]), sum(counts[-1][13:])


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
    rows = inventory(19)[0]
    cols, high = inventory(17)
    if (rows, cols, high) != (376, 223, 7):
        raise ValueError("unexpected sizes")
    seeds = base.read_words("limited/spiders.xz.txt", 2369,
                            "d220a23ebe183c00139ae27a2fc9ae779ae7f38da55e56543a4bff64c77c7bc1")
    print(f"Using the high-degree theorem for {rows * high} pairs", flush=True)
    with tempfile.TemporaryDirectory() as path:
        tmp = Path(path)
        holes = shared["reports"](tmp, bank, seeds, args.threads, "spiders", (rows, cols-high))
        print("Before individual placements", len(holes), flush=True)
        runner = single.compile_runner(tmp)
        holes -= single.single(runner)
        print("Remaining after individual placements", len(holes), flush=True)
        holes -= single.bundle(runner, "spiders", 125)
        if holes:
            raise RuntimeError(f"unresolved pairs {len(holes)} including {sorted(holes)[:5]}")
    base.confirm_bank(bank)
    print(f"PASS all {rows * cols:,} spider pairs")
