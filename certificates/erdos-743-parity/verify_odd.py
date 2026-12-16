"""Regenerate and check the odd half at 17. See verify.py for the joint replay."""
from hashlib import sha256
import json
from math import prod
from pathlib import Path
import subprocess as sp
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent


def replay():
    python = [sys.executable, "-IB"]
    files = [HERE / name for name in
             ("hosts15.txt", "extra17.txt", "rectangles.txt", "splits.txt")]
    sp.run([*python, str(HERE / "grouped_controls.py")], check=True)
    with TemporaryDirectory() as tmp:
        binary = str(Path(tmp) / "pair")
        sp.run(["c++", "-O3", "-std=c++17", str(HERE / "pair.cpp"), "-o", binary],
               check=True)
        with sp.Popen([binary, *map(str, files)], stdout=sp.PIPE) as source:
            try:
                result = sp.run([*python, str(HERE / "odd.py"), "17"],
                                stdin=source.stdout, stdout=sp.PIPE, text=True, check=True)
            finally:
                source.stdout.close()
            if source.wait() != 0:
                raise ValueError("grouped witness generator failed")
    data = json.loads(result.stdout)
    if data.get("verified") is not True or data.get("odd") != 17:
        raise ValueError("unexpected grouped verdict")
    counts = data["tree_counts"]
    if len(counts) != 16 or min(counts) <= 0:
        raise ValueError("incomplete grouped catalogue")
    data["odd_sequences"] = prod(counts[1::2])
    data["inputs"] = {f.name: sha256(f.read_bytes()).hexdigest() for f in files}
    if data != json.loads((HERE / "odd17.json").read_text()):
        raise ValueError(f"odd receipt mismatch: {data!r}")
    return data


if __name__ == "__main__":
    if len(sys.argv) != 1:
        sys.exit("this replay takes no arguments")
    print(json.dumps(replay(), sort_keys=True, separators=(",", ":")))
    print("receipt-checked: odd17.json")
