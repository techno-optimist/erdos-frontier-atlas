"""Compare the two readers' accepted tree ID spellings on existing inputs."""
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
parse = runpy.run_path(str(HERE / "verify_weave.py"))["pair_ids"]
read = runpy.run_path(str(HERE / "check_bundle.py"))["read"]


def check(runner):
    valid = [b"0 0", b"317954 48628", b"42087 23735"]
    for path in sorted(HERE.glob("*.xz.txt")):
        rows = read(path)
        if rows[0] == b"WEAVE1":
            valid.extend(row[2:] for row in rows if row.startswith(b"M "))
    valid.extend((HERE.parent / "products" / "singles.txt").read_bytes().splitlines())
    pairs = {parse(row) for row in valid}
    bad = [b"1 2_3735", b"1 23735x", b"1 +3", b"01 1", b"1 03",
           b"-1 1", b"2", b"317955 0", b"0 48629"]
    with tempfile.TemporaryDirectory() as work:
        file = Path(work) / "pairs"
        command = [runner, "--trees", file]
        file.write_bytes(b"".join(f"{i} {j}\n".encode() for i, j in sorted(pairs)))
        result = subprocess.check_output(command)
        if len(result.splitlines()) != len(pairs):
            raise ValueError("incomplete valid list")
        for row in bad:
            try:
                parse(row)
            except ValueError:
                pass
            else:
                raise ValueError(("Python accepted", row))
            file.write_bytes(row + b"\n")
            if not subprocess.run(command, capture_output=True).returncode:
                raise ValueError(("C++ accepted", row))
    print("PASS", len(valid), "records including three controls,", len(pairs),
          "distinct pairs and", len(bad), "malformed records")


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve())
