"""Check the compact parity certificate without writing in the source tree."""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from math import prod
import json
import re
import subprocess as sp
import sys

HERE = Path(__file__).resolve().parent
ORDER = 15


def require(ok, message):
    if not ok:
        raise ValueError(message)


def replay(order):
    hosts = HERE / f"hosts{order}.txt"
    python = [sys.executable, "-IB"]
    sp.run([*python, str(HERE / "controls.py")], check=True)
    with TemporaryDirectory() as tmp:
        binary = str(Path(tmp) / "replay")
        sp.run(["c++", "-O3", "-std=c++17", str(HERE / "replay.cpp"), "-o", binary],
               check=True)
        with sp.Popen([binary, str(order), str(hosts), "--emit"], stdout=sp.PIPE) as source:
            try:
                result = sp.run([*python, str(HERE / "stream.py"), str(order)],
                                stdin=source.stdout, stdout=sp.PIPE, text=True, check=True)
            finally:
                source.stdout.close()
            require(source.wait() == 0, "witness generator failed")
    lines = result.stdout.splitlines()
    require(len(lines) == 2, "expected two checker lines")
    header = re.fullmatch(r"ACCEPT K=(\d+) blocks=(\d+) arcs=(\d+) states=(\d+)", lines[0])
    require(header is not None and int(header[1]) == order, "wrong order or checker verdict")
    prefix = f"Tree counts from 2 to {order}: "
    require(lines[1].startswith(prefix), "missing tree counts")
    counts = list(map(int, lines[1][len(prefix):].split()))
    require(len(counts) == order - 1 and min(counts) > 0, "incomplete inventory")
    return dict(order=order, hosts_sha256=sha256(hosts.read_bytes()).hexdigest(),
                blocks=int(header[2]), arcs=int(header[3]), states=int(header[4]),
                tree_counts=counts, shape_sequences=prod(counts), verified=True)


if __name__ == "__main__":
    require(len(sys.argv) == 1, "this replay takes no arguments")
    evidence = replay(ORDER)
    expected = json.loads((HERE / "receipt.json").read_text())
    require(evidence == expected, f"receipt mismatch: {evidence!r}")
    print(json.dumps(evidence, sort_keys=True, separators=(",", ":")))
    print("receipt-checked: receipt.json")
