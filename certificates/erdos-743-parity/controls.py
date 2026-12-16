#!/usr/bin/env python3
"""Black-box positive and negative tests for stream.py, including Python -O mode."""

from pathlib import Path
import subprocess
import sys


# Two distinct level-four blocks have the same host. Block 4 supports the
# path but misses the star. Block 5 supports the star but misses the path.
# Each of the six top shapes can choose between those two continuations.
SMALL = b"""G 0
G 1
G 2 2 1
0 -
G 3 6 1 1
1 -
G 4 14 5 3 1
2 01
G 4 14 5 3 1
2 12
G 5 30 13 3 3 1
3 012
3 023
3 123
G 6 62 29 11 7 3 1
4 0123
5 0123
4 0124
5 0124
4 0231
5 0231
4 0234
5 0234
4 1024
5 1024
4 1234
5 1234
"""


def check(args, data, expect):
    cmd = [sys.executable, "-IBO", str(Path(__file__).with_name("stream.py")), *args]
    run = subprocess.run(cmd, input=data, capture_output=True)
    if expect == "ACCEPT":
        ok = run.returncode == 0 and run.stdout.startswith(b"ACCEPT") and not run.stderr
    else:
        ok = run.returncode != 0 and expect.encode() in run.stderr and not run.stdout
    if not ok:
        raise SystemExit(f"expected {expect}, got {run}")


def main():
    check(["6"], SMALL, "ACCEPT")
    check(["6"], SMALL + b"5 1234\n", "ACCEPT")
    check([], SMALL, "usage")
    check(["6", "7"], SMALL, "usage")
    check(["0"], SMALL, "expected order")
    check(["7"], SMALL, "missing proof levels")
    check(["6"], b"", "missing proof levels")
    changes = [
        (b"G 0\n", b"", "level sequence"),
        (b"G 1\n", b"G 1\nG 1\n", "level sequence"),
        (b"G 0", b"G 0 0", "may not carry masks"),
        (b"G 2 2 1", b"G 2 2", "vertex count"),
        (b"G 2 2 1", b"G 2 2 1 0", "isolated"),
        (b"G 2 2 1", b"G 2 6 1", "mask"),
        (b"G 2 2 1", b"G 2 3 1", "loop"),
        (b"G 3 6 1 1", b"G 3 6 1 2", "asymmetric"),
        (b"G 3 6 1 1", b"G 3 6 5 3", "number of edges"),
        (b"G 5 30 13 3 3 1", b"G 5 30 5 3 17 9\n3 034\nG 5 30 13 3 3 1",
         "not a tree"),
        (b"G 6 62", b"G 5 30 21 3 1 3\nG 6 62", "not H_5"),
        (b"0 -", b"1 -", "earlier child"),
        (b"0 -", b"0 0", "empty injection"),
        (b"2 01", b"4 01", "earlier child"),
        (b"2 01", b"3 01", "earlier child"),
        (b"2 01", b"2 23", "absent from parent"),
        (b"2 01", b"2 00", "invalid injection"),
        (b"2 01", b"2 0", "invalid injection"),
        (b"2 01", b"2 0A", "invalid injection"),
        (b"2 01", b"2 0\x00", "invalid injection"),
        (b"2 01", b"2 0a", "invalid injection"),
        (b"2 01", b"2 01 23", "malformed"),
        (b"2 01", b"+2 01", "decimal"),
        (b"2 12", b"2 02", "no continuation"),
        (b"3 023\n", b"", "no continuation"),
        (b"4 0123\n5 0123\n", b"", "no continuation"),
        # Every shape at each level remains accessible in isolation. A
        # successful transition at level six can still constrain level four.
        (b"4 0123\n5 0123\n4 0124\n5 0124\n", b"4 0123\n5 0124\n",
         "no continuation"),
    ]
    for old, new, expect in changes:
        if SMALL.count(old) != 1:
            raise SystemExit(f"ambiguous test mutation {old!r}")
        check(["6"], SMALL.replace(old, new), expect)
    check(["6"], SMALL + b"G 6 62 29 11 7 1 3\n", "asymmetric")
    check(["6"], SMALL + b"G 6 62 29 11 7 3 1\n", "no continuation")
    check(["6"], SMALL + b"G 6 62 30 9 7 3 1\n", "loop")
    check(["6"], SMALL + b"G 6 62 45 11 7 1 3\n", "not H_6")
    print("PASS verification controls")


if __name__ == "__main__":
    main()
