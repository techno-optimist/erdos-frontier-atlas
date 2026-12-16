"""An explicit seven-vertex grouped proof, with one fault at a time."""
from pathlib import Path
import json
import subprocess
import sys

# Seven rectangles, in both orientations, and three individual splits.
SMALL = b"""G 0
G 1
G 2 2 1
0 -
G 3 6 1 1
1 -
G 4 14 5 3 1
2 01
2 12
G 5 30 13 3 3 1
3 012
3 023
3 123
PAIRS
H 7 30 13 3 3 1
A 12345
A 02345
A 10345
A 02341
A 01345
A 02135
A 02134
A 01235
M 7 22 57 1 2 3 2
A 012345
B 3 024
M 7 28 56 1 3 3 2
A 012345
B 3 145
M 7 28 56 1 3 3 2
A 012345
B 3 401
M 5 68 60 27 6 6 2 1
A 0123456
B 3 214
M 5 98 57 24 6 6 3 1
A 0123456
B 3 145
M 5 114 25 24 6 7 1 1
A 0123456
B 3 401
D 3 123 72 48 24 5 6 2 1
D 3 201 72 48 24 5 6 2 1
D 3 015 72 48 24 5 6 2 1
"""


def run(data, error=None):
    command = [sys.executable, "-IBO", str(Path(__file__).with_name("odd.py")), "7"]
    p = subprocess.run(command, input=data.decode(), capture_output=True, text=True)
    if error is None:
        ok = p.returncode == 0 and not p.stderr and json.loads(p.stdout)["pairs"] == 33
    else:
        ok = p.returncode != 0 and error in p.stderr and not p.stdout
    if not ok:
        raise ValueError(f"expected {error!r}, got {p}")


def main():
    run(SMALL)
    run(SMALL + b"D 3 015 72 48 24 5 6 2 1\n")
    run(SMALL.split(b"PAIRS")[0], "missing PAIRS")
    run(SMALL.split(b"H 7")[0], "uncovered pair")
    for before, after, error in (
        (b"3 023\n", b"", "no continuation"),
        (b"H 7", b"H 8", "bad first order"),
        (b"M 7 22", b"H 7 22", "invalid half-graph shortcut"),
        (b"A 12345\n", b"", "uncovered pair"),
        (b"A 12345", b"A 12344", "invalid injection"),
        (b"B 3 024", b"B 2 01", "bad terminal level"),
        (b"B 3 024", b"B 3 334", "invalid injection"),
        (b"B 3 024", b"B 3 235", "absent from parent"),
        (b"B 3 024\n", b"", "empty rectangle"),
        (b"M 7 22 57 1 2 3 2\nA 012345\nB 3 024\n", b"", "uncovered pair"),
        (b"M 5 68 60 27 6 6 2 1\nA 0123456\nB 3 214\n", b"", "uncovered pair"),
        (b"D 3 015 72 48 24 5 6 2 1\n", b"", "uncovered pair"),
        (b"D 3 015", b"D 3 001", "invalid injection"),
        (b"D 3 015", b"D 3 023", "overlapping or absent"),
        (b"D 3 015 72", b"D 3 015 73", "invalid mask"),
        (b"D 3 015", b"B 3 015", "malformed pair"),
    ):
        if SMALL.count(before) != 1:
            raise ValueError("nonunique mutation")
        run(SMALL.replace(before, after), error)
    print("PASS grouped controls")


if __name__ == "__main__":
    main()
