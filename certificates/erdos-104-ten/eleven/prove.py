"""Check the upper bound for eleven points including its ten-point dependencies."""
import argparse
import json
from pathlib import Path
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true", help="trust both shortlists")
    quick = parser.parse_args().quick
    here = Path(__file__).resolve().parent
    for script in (here.parent/"classification"/"classify.py", here/"verify11.py"):
        command = [sys.executable, "-IB", str(script)]
        subprocess.run(command + (["--quick"] if quick else []), check=True)
    print(json.dumps({"upper_11": None if quick else 32,
                      "erdos104_solved": False}, separators=(",", ":")))


if __name__ == "__main__":
    main()
