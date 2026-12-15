"""Replay the cubic, two-component and multiple-piece disk comparisons."""
from pathlib import Path
import os
import subprocess
import sys
import tempfile


def main():
    root = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory(prefix="atlas-509-") as tmp:
        out = str(Path(tmp) / "cubic")
        subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O3",
                        "cubic.cpp", "-o", out], cwd=root, check=True)
        for mode in ([], ["--bernstein"]):
            subprocess.run([out, *mode], cwd=root, check=True)
    for script in ("check.py", "uniform.py", "support_check.py", "support_alt.py",
                   "many.py", "rays.py", "acute_verify.py", "focal.py", "twin.py",
                   "edge.py", "independent.py"):
        subprocess.run([sys.executable, "-IB", script], cwd=root, check=True)
    print("PASS cubic sublevels, two continua, disk partitions and ray comparisons")


if __name__ == "__main__":
    main()
