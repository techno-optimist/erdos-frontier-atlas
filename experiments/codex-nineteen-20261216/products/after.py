"""Replay extra products on the exact complement of the 505-host run."""
import argparse
import lzma
from hashlib import sha256
import importlib.util
from pathlib import Path
import re
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


base = load("products", HERE / "check.py")
bank = base.DESTINATIONS / "bank505.txt"
START = "833bec81d7b7783256db2ceaefc7c3eb36c4a4b94c762dc993a24f5997de3911"
SWEEP = "d686b8f948f2138506d90ee6bfdcb89f1d2e41650a01dd73201db092d6cd8990"


def encode(pairs):
    return b"".join(f"{i} {j}\n".encode("ascii") for i, j in pairs)


def confirm(pairs, count, digest):
    if len(pairs) != count or sha256(encode(pairs)).hexdigest() != digest:
        raise ValueError("wrong complement")


def run(cmd, data):
    trial = subprocess.run(cmd, input=data, capture_output=True)
    line, sep, gaps = trial.stderr.partition(b"GAPS\n")
    if trial.returncode or not sep:
        raise RuntimeError(f"proof failed {cmd}: {line.decode()[:800]}")
    print(line.decode().strip(), flush=True)
    record = re.search(rb"products (\d+) outer (\d+) inner (\d+) missing (\d+)\n$", line)
    if not record:
        raise ValueError("missing product counts")
    return trial.stdout, gaps, tuple(map(int, record.groups()))


def stage(paths, which, pairs, words, workers):
    producer, reader, translator = paths
    initial = encode(pairs)
    other = subprocess.check_output([translator, "--reverse"], input=initial)
    if subprocess.check_output([translator, "--translate"], input=other) != initial:
        raise ValueError("input rank conversion")
    prefix = f"{len(pairs)}\n".encode("ascii")
    # At this stage the sparse proof fits into memory. Give the verifier
    # the same challenge, in its own numbering, separately from that proof.
    print("Testing", which, "on", len(pairs), "pairs", flush=True)
    proof, a, first = run([producer, bank, str(workers), which], prefix + initial + words)
    unused, b, second = run([reader, bank, which], prefix + other + proof)
    if first != second or unused or first[-1] > len(pairs):
        raise ValueError("mismatched statistics")
    result = base.compare_reports([a, b], translator, base.TOTAL - first[-1])
    if not set(result) <= set(pairs):
        raise ValueError("unexpected pair")
    return result


def sweep(paths, pairs, workers):
    confirm(pairs, 190615, START)
    words = base.read_words("sweep505.xz.txt", 50433,
                            "b49fc91053a521ff384910ef68914e341048a5dc42b02ed73e441546d95e7626")
    remaining = stage(paths, "ordinary", pairs, words, workers)
    confirm(remaining, 77640, SWEEP)
    return remaining


def changed(paths, pairs, workers):
    words = base.read_words("changed.xz.txt", 17960,
                            "72ecaec19f3bbf8d9bfc8d6e7707b0e95020b4c52faf33ecb9f644355c45e7f7")
    confirm(pairs, 77640, SWEEP)
    remaining = stage(paths, "changed", pairs, words, workers)
    confirm(remaining, 53032, "a51517f074e2be37e8dc9f6a78e8f9672fd6c4cac0a0098a17426ef6f49327c0")
    return remaining


def deeper(paths, pairs, workers):
    confirm(pairs, 53032, "a51517f074e2be37e8dc9f6a78e8f9672fd6c4cac0a0098a17426ef6f49327c0")
    words = base.read_words("deeper.xz.txt", 6923,
                            "e13200c060976293fb85c653fc73fc5c2c80b803f2f40d062f1dd439f2694d3d")
    remaining = stage(paths, "changed", pairs, words, workers)
    confirm(remaining, 43214, "7905dab5c761d8ef08d85e0b0b0eed2ffd1a5d0b2970ea31c321116a29afac40")
    return remaining


def read_start(path):
    # Cache files are only a way of splitting a long replay at an exact
    # checkpoint. Both the digest and the pair count must match.
    raw = lzma.decompress(path.read_bytes())
    if sha256(raw).hexdigest() != START:
        raise ValueError("wrong cache digest")
    pairs = [tuple(map(int, line.split())) for line in raw.splitlines()]
    confirm(pairs, 190615, START)
    return pairs


def ordinary2(paths, pairs, workers):
    confirm(pairs, 43214, "7905dab5c761d8ef08d85e0b0b0eed2ffd1a5d0b2970ea31c321116a29afac40")
    words = base.read_words("ordinary2.xz.txt", 4777,
                            "22376c4cadc61cb62a3da2f34e55bdd710505ed2e544e8df4f808fa217a0f844")
    remaining = stage(paths, "ordinary", pairs, words, workers)
    confirm(remaining, 36206, "22e91455d6865ede52959db8404a1c0d9d376708a801ff1fb30dc7435328a335")
    return remaining


def third(paths, pairs, workers):
    confirm(pairs, 36206, "22e91455d6865ede52959db8404a1c0d9d376708a801ff1fb30dc7435328a335")
    words = base.read_words("third.xz.txt", 4599,
                            "483f1263726f257f51e995b7082787e83c4cee5672bb39a78ca58ddda365b53a")
    remaining = stage(paths, "third", pairs, words, workers)
    confirm(remaining, 22410, "5e660484a36ef1213a666ac60124dc23043c9ed1ccbc0290cb83d576827cc995")
    return remaining


def third2(paths, pairs, workers):
    confirm(pairs, 22410, "5e660484a36ef1213a666ac60124dc23043c9ed1ccbc0290cb83d576827cc995")
    words = base.read_words("third2.xz.txt", 998,
                            "2f1629299a35c7b000c15e2481095a95b7a9935fe8d3c1ccb0860e83ef384f05")
    remaining = stage(paths, "third", pairs, words, workers)
    confirm(remaining, 20938, "5aaf0fe16e5d1303331179da734436ea2eea9ff05408edfc72a3c3d7b4178771")
    return remaining


def summary(pairs):
    rows = len({r for r, _ in pairs})
    cols = len({b for _, b in pairs})
    print(f"Complete rows {317955-rows:,} columns {48629-cols:,}")
    print(f"Covered {base.TOTAL-len(pairs):,} of {base.TOTAL:,}, remaining {len(pairs):,}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--threads", type=int, default=2, choices=range(1, 65), metavar="N")
    parser.add_argument("--products-only", action="store_true",
                        help="assume the separately verified lower graph list")
    parser.add_argument("--write-final", type=Path, help="save the final ordered pairs as XZ text")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--write-start", type=Path,
                       help="save the first complement after comparing all 190,615 pairs")
    group.add_argument("--from-start", type=Path,
                       help="assume the extended replay and check its complement digest")
    args = parser.parse_args()
    base.confirm_bank(bank)
    if not args.products_only:
        base.verify_lower(bank)
    with tempfile.TemporaryDirectory() as work:
        tmp = Path(work)
        translator = base.compile_program(tmp, "ranks")
        if args.from_start:
            pairs = read_start(args.from_start)
            print("Assuming the extended replay at", START, flush=True)
        else:
            seeds, expected = base.get_seeds("extended")
            subprocess.run([translator], check=True)
            pairs = base.check_stream(tmp, bank, seeds, args.threads, expected, True, True)
            confirm(pairs, 190615, START)
            if args.write_start:
                with args.write_start.open("xb") as f:
                    f.write(lzma.compress(encode(pairs)))
        paths = (base.compile_program(tmp, "after"),
                 base.compile_program(tmp, "after_check"), translator)
        for test in (sweep, changed, deeper, ordinary2, third, third2):
            pairs = test(paths, pairs, args.threads)
            summary(pairs)
        base.confirm_bank(bank)
        if args.write_final:
            with args.write_final.open('xb') as f:
                f.write(lzma.compress(encode(pairs)))


if __name__ == "__main__":
    main()
