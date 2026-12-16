"""Exercise the two sparse reporters and deliberately alter the resulting lists."""
from pathlib import Path
import importlib.util
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("products", HERE / "check.py")
base = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(base)


def run(tmp):
    for name in ("independent", "replay"):
        subprocess.run([base.compile_program(tmp, name), "--controls"], check=True)
    translate = base.compile_program(tmp, "ranks")
    ranks = b"0 0\n317954 48628\n"
    cells = subprocess.check_output([translate, "--translate"], input=ranks)
    base.compare_reports([cells, ranks], translate, base.TOTAL-2)
    for data, expected in (
            (cells.splitlines(True)[0]*2, "duplicate gap"),
            (b"317955 0\n0 1\n", "invalid gap list"),
            (b"4 9\n5 8\n", "gap lists differ"),
            (cells[:1], "inconsistent gap list sizes")):
        try:
            base.compare_reports([data, ranks], translate, base.TOTAL-2)
        except ValueError as exc:
            if str(exc) != expected:
                raise
        else:
            raise RuntimeError("accepted damaged report")
    print("PASS sparse report controls")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as path:
        run(Path(path))
