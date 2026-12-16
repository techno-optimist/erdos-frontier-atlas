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
ORDER = 16


def require(ok, message):
    if not ok:
        raise ValueError(message)


def replay(order):
    files = [HERE / "hosts15.txt", HERE / "extra16.txt"]
    python = [sys.executable, "-IB"]
    sp.run([*python, str(HERE / "controls.py")], check=True)
    with TemporaryDirectory() as tmp:
        binary = str(Path(tmp) / "replay")
        sp.run(["c++", "-O3", "-std=c++17", str(HERE / "replay.cpp"), "-o", binary],
               check=True)
        with sp.Popen([binary, str(order), *map(str, files), "--emit"], stdout=sp.PIPE) as source:
            try:
                result = sp.run([*python, str(HERE / "stream.py"), str(order)],
                                stdin=source.stdout, stdout=sp.PIPE, text=True, check=True)
            finally:
                source.stdout.close()
            require(source.wait() == 0, "witness generator failed")
    lines = result.stdout.splitlines()
    require(len(lines) == 2, "expected two checker lines")
    header = re.fullmatch(r"ACCEPT K=(\d+) blocks=(\d+) arcs=(\d+) unions=(\d+)", lines[0])
    require(header is not None and int(header[1]) == order, "wrong order or checker verdict")
    prefix = f"Tree counts from 2 to {order}: "
    require(lines[1].startswith(prefix), "missing tree counts")
    counts = list(map(int, lines[1][len(prefix):].split()))
    require(len(counts) == order - 1 and min(counts) > 0, "incomplete inventory")
    return dict(order=order,
                inputs={f.name: sha256(f.read_bytes()).hexdigest() for f in files},
                blocks=int(header[2]), arcs=int(header[3]), unions=int(header[4]),
                tree_counts=counts, shape_sequences=prod(counts), verified=True)


if __name__ == "__main__":
    require(sys.argv[1:] in ([], ["--through-17"], ["--through-18"]),
            "usage: verify.py [--through-17 | --through-18]")
    evidence = replay(ORDER)
    expected = json.loads((HERE / "receipt.json").read_text())
    require(evidence == expected, f"receipt mismatch: {evidence!r}")
    print(json.dumps(evidence, sort_keys=True, separators=(",", ":")))
    print("receipt-checked: receipt.json")
    if sys.argv[1:]:
        # The order-16 replay establishes H_16 and H_15. Combining H_16
        # with the independently replayed H_17 covers consecutive orders.
        sp.run([sys.executable, "-IB", str(HERE / "verify_odd.py")], check=True)
        odd = json.loads((HERE / "odd17.json").read_text())
        counts = odd["tree_counts"]
        require(counts[:-1] == evidence["tree_counts"], "catalogue disagreement")
        require(prod(counts[::2]) * odd["odd_sequences"] == prod(counts),
                "parity product mismatch")
        print(json.dumps(dict(order=17, shape_sequences=prod(counts), verified=True),
                         sort_keys=True, separators=(",", ":")))
        if sys.argv[1] == "--through-18":
            # H_18 supplies the even trees. The complement after reversing
            # H_17 has already been checked on every odd sequence.
            folder = HERE.parents[1] / "experiments" / "codex-tree-lab-20261216" / "packing"
            names = ("leaves18.txt", "destinations.txt", "crossing.txt", "continued.txt",
                     "deeper.txt", "harder.txt", "islands.txt")
            inputs = {f: sha256((folder / f).read_bytes()).hexdigest() for f in names}
            result = sp.run([sys.executable, "-IB", str(folder / "finale.py")],
                            stdout=sp.PIPE, text=True, check=True)
            print(result.stdout, end="")
            n = 123867
            pairs = counts[-2] * n
            require(result.stdout.splitlines()[-1] ==
                    f"PASS {pairs:,} of {pairs:,} pairs, 0 still open",
                    "missing H18 coverage verdict")
            counts = counts + [n]
            even = prod(counts[::2])
            require(even * odd["odd_sequences"] == prod(counts), "parity product mismatch")
            final = dict(order=18, pairs=pairs, tree_counts=counts, even_sequences=even,
                         shape_sequences=prod(counts), inputs=inputs, verified=True)
            require(final == json.loads((HERE / "even18.json").read_text()),
                    f"receipt mismatch: {final!r}")
            print(json.dumps(final, sort_keys=True, separators=(",", ":")))
            print("receipt-checked: even18.json")
