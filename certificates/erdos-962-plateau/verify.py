"""Verify a finite plateau of A327909. See README.md for the counting argument."""

import argparse
import hashlib
import json
import subprocess
import math
from pathlib import Path
import runpy
import tempfile

HERE = Path(__file__).resolve().parent
factor = runpy.run_path(str(HERE / "factor_run.py"))
engine = runpy.run_path(str(HERE / "sweep.py"))
S = 1_575_356_265_925
ANCHOR = 2003
LENGTH = 2203
PARTS = 80


def require(ok, message):
    if not ok:
        raise ValueError(message)


def smooth(m, modulus):
    # Repeated gcd with a factorial removes all and only primes <= threshold.
    while True:
        common = math.gcd(m, modulus)
        if common == 1:
            return m == 1
        m //= common
        modulus = common


def gcd_summary(lo, hi, threshold):
    modulus = math.factorial(threshold)
    hits = [i for i in range(lo, hi+1) if smooth(i, modulus)]
    spans = [(y-x, -x) for x, y in zip(hits, hits[1:])]
    width, neg_left = max(spans, default=(0, 0))
    return [lo, hi, len(hits), hits[0] if hits else 0, hits[-1] if hits else 0,
            -neg_left, width]


def check_witness(report):
    actual = factor["audit"](S, ANCHOR, LENGTH)
    require(actual == report, "factorization report differs")
    require(actual["minimum_gpf"] == 2311 and
            [hit["offset"] for hit in actual["ties"]] == [2107], "minimum")
    cap = math.factorial(2310)
    require(all(not smooth(m, cap) for m in range(S, S+LENGTH)), "weak interior")
    require(smooth(S+2107, 2311*cap), "expected cutoff missed")
    for m in (S-1, S+LENGTH):
        require(smooth(m, math.factorial(ANCHOR)), "missing boundary")
    try:
        factor["audit"](S, ANCHOR, LENGTH+1)
    except ValueError as exc:
        require("interior" in str(exc), "unexpected failure for overlong run")
    else:
        raise ValueError("overlong run accepted")


def check_scan(binary):
    # Cover all cutoffs, both sides of powers of two, the byte-mask boundary
    # at 2^32, empty and singleton blocks, and gaps crossing a block boundary.
    cases = [(1, 1), (1, 4097), (S, S+LENGTH-1), (S-32770, S+LENGTH+1),
             (2**32, 2**32+15), (2**44-256, 2**44-1)]
    cases.extend((2**b-17, 2**b+127) for b in range(5, 44))
    for lo, hi in cases:
        got = engine["scan"](binary, lo, hi, ANCHOR)
        require(got == gcd_summary(lo, hi, ANCHOR), f"scan mismatch on {lo}..{hi}")
    for t in (1024, 2204, 4096):
        lo, hi = S-31, S+LENGTH+100
        require(engine["scan"](binary, lo, hi, t) == gcd_summary(lo, hi, t),
                f"wrong smoothness for threshold {t}")
    pieces = list(engine["sweep"](binary, S-1, S+LENGTH, ANCHOR, 7, 1))
    summary = engine["combine"](pieces, S-1, S+LENGTH)
    require(summary == [2, S-1, S+LENGTH, S-1, LENGTH+1], "lost straddling gap")
    for bad in (pieces[:-1], pieces[:2] + pieces[3:], pieces + pieces[-1:]):
        try:
            engine["combine"](bad, S-1, S+LENGTH)
        except ValueError:
            continue
        raise ValueError("invalid scan coverage accepted")


def validate(rows, expected):
    intervals = engine["ranges"](1, S-1, PARTS)
    require([(row[0], row[1]) for row in rows] == intervals, "wrong partition")
    summary = engine["combine"](rows, 1, S-1)
    require(summary == expected, "unexpected scan total")
    _, first, last, left, span = summary
    require(first == 1 and last == S-1 and span <= ANCHOR, "earlier start possible")
    require(gcd_summary(left, left+span, ANCHOR)[2:] == [2, left, left+span, left, span],
            "reported earlier gap fails independent check")
    return span - 1


def next_bound(data, binary):
    # Start at the smooth blocker. Ignore the unfinished tail after the last hit.
    lo = S+LENGTH
    hi = lo+10**9
    _, _, count, first, last, left, span = engine["scan"](binary, lo, hi, LENGTH+1)
    require([count, first, last, left, span] == data["next_scan"], "forward scan mismatch")
    require(first == lo and last+1 == data["next_lower"] and span <= LENGTH+1,
            "forward bound failed")
    source = HERE.parent / "erdos-962" / "chunk.c"
    require(hashlib.sha256(source.read_bytes()).hexdigest() ==
            "3cbb4b3691016b244a2d04367649b71738223465005fe8bd6d6e1728b6ebe096",
            "unexpected product-sieve source")
    other = binary.with_name("product")
    subprocess.run(["cc", "-std=c11", "-O3", str(source), "-o", str(other)], check=True)
    lines = subprocess.check_output([str(other), str(lo), str(hi), str(LENGTH+1)],
                                    text=True).splitlines()
    gaps = [r for r in lines if r.startswith("G 2203 ")]
    endpoints = [r for r in lines if r.startswith("F 2203 ")]
    require(endpoints == [f"F 2203 {first} {last}"], "product-sieve endpoints")
    require(gaps and gaps[-1] == f"G 2203 {left+1} {span-1}", "product-sieve maximum")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--full", action="store_true", help="recompute [1,S-1] in C")
    mode.add_argument("--bridge", action="store_true", help="recompute from the prior a(2000) boundary")
    parser.add_argument("--jobs", type=int, default=2, choices=range(1, 17))
    args = parser.parse_args()
    data = json.loads((HERE / "RESULT.json").read_text(encoding="utf-8"))
    check_witness(data["witness"])
    longest = validate(data["pieces"], data["summary"])
    require(data["threshold"] == ANCHOR and data["next_lower"] == 1576356268089,
            "incorrect claim metadata")
    print("Both witness checks passed. Minimum greatest prime factor 2311 at offset 2107.")
    print(f"Earlier maximum in receipt: {longest}. Shifted and overlong windows rejected.")
    with tempfile.TemporaryDirectory() as td:
        binary = Path(td) / "scan"
        engine["compile_scan"](binary)
        check_scan(binary)
        print("Scan controls passed, including byte boundary, straddling gaps and missing pieces.")
        if args.full or args.bridge:
            next_bound(data, binary)
            print("Forward bound checked by both sieves.")
        if args.full:
            rows = list(engine["sweep"](binary, 1, S-1, ANCHOR, PARTS, args.jobs))
            require(rows == data["pieces"], "fresh partition differs from receipt")
            validate(rows, data["summary"])
        elif args.bridge:
            lo = 1550254764942
            rows = list(engine["sweep"](binary, lo, S-1, ANCHOR, 8, args.jobs))
            result = engine["combine"](rows, lo, S-1)
            require(result == data["bridge"] and result[1:3] == [lo, S-1] and
                    result[-1] <= ANCHOR, "bridge does not exclude all earlier starts")
            print("Bridge passed, conditional on the atlas's a(2000).")
        else:
            print("Receipt and controls only. Use --full to recompute minimality.")
    print(json.dumps({"verified_witness": True, "minimality_from_one": args.full,
                      "bridge_replayed": args.bridge}, separators=(",", ":")))


if __name__ == "__main__":
    main()
