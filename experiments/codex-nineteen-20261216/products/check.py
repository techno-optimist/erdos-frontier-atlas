"""Replay both product readers, streaming actual injections through a pipe."""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import shlex
import os
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
BANK = HERE.parent / "destinations" / "bank120.txt"
BANK_HASH = "2a2c3af8325988078577977cd1b81a5de739900942cdd1e231912dcbfd23552a"


def confirm_bank():
    if sha256(BANK.read_bytes()).hexdigest() != BANK_HASH:
        raise ValueError("the destination bank changed")


TOTAL = 317955 * 48629
SMALL_COUNT = 2458109929
FULL_COUNT = None  # Discovery run. No asserted total for the longer file yet.


def compile_program(tmp, name):
    binary = tmp / name
    compiler = shlex.split(os.environ.get("CXX", "c++"))
    subprocess.run([*compiler, "-std=c++17", "-O3", "-pthread",
                    str(HERE / (name + ".cpp")), "-o", str(binary)], check=True)
    return binary


def check_stream(tmp, test, workers, expected):
    replay = compile_program(tmp, "replay")
    separate = compile_program(tmp, "independent")
    subprocess.run([replay, "--controls"], check=True)
    # The two tiny text logs are read after both processes have exited.
    # Never materialize the binary proof.
    cmd = [replay, BANK, test, str(workers), "--stream"]
    paths = [tmp / "first.log", tmp / "second.log"]
    with paths[0].open("wb") as a, paths[1].open("wb") as b:
        with subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=a) as producer:
            try:
                verify = [separate, BANK] + ([str(expected)] if expected is not None else [])
                other = subprocess.run(verify,
                                       stdin=producer.stdout, stderr=b)
            finally:
                producer.stdout.close()
            first_code = producer.wait()
    texts = [p.read_text() for p in paths]
    for t in texts:
        print(t.rstrip())
    if first_code or other.returncode:
        raise RuntimeError("replay failed")
    pattern = r"complete rows (\d+) columns (\d+) certified pairs (\d+)"
    totals = [re.findall(pattern, t) for t in texts]
    counts = [re.findall(r"products (\d+) outer (\d+) inner (\d+)", t) for t in texts]
    if not totals[0] or not counts[0] or not counts[1]:
        raise RuntimeError('missing totals')
    actual = int(totals[0][0][2])
    if (totals[0] != totals[1] or len(totals[0]) != 1 or
            (expected is not None and actual != expected) or counts[0][-1] != counts[1][-1]):
        raise RuntimeError("inconsistent replay totals")
    print(f"Readers agree on {actual:,} pairs, {TOTAL-actual:,} without a witness here")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--small", action="store_true", help="use four products")
    parser.add_argument("--threads", type=int, default=2)
    parser.add_argument("--products-only", action="store_true",
                        help="assume the linked lower-order prerequisites, including the 120 destinations")
    args = parser.parse_args()
    confirm_bank()
    if not args.products_only:
        base = HERE.parents[2] / "certificates" / "erdos-743-parity"
        subprocess.run([sys.executable, "-IB", BANK.parent / "verify_bank.py", base,
                        BANK.parent / "data120.txt", BANK], check=True)
        confirm_bank()
    if not 1 <= args.threads <= 64:
        parser.error("choose 1 to 64 workers")
    seeds = HERE / ("small.txt" if args.small else "middle.txt")
    expected = SMALL_COUNT if args.small else FULL_COUNT
    with tempfile.TemporaryDirectory() as work:
        tmp = Path(work)
        subprocess.run([compile_program(tmp, "ranks")], check=True)
        check_stream(tmp, seeds, args.threads, expected)
        confirm_bank()


if __name__ == "__main__":
    main()
