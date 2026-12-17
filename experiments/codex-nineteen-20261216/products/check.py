"""Replay both product readers, streaming actual injections through a pipe."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import base64
import lzma
from hashlib import sha256
from pathlib import Path
import re
import shlex
import os
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
DESTINATIONS = HERE.parent / "destinations"
BANK_DIGESTS = {
    "bank505.txt": "b82855d48084ec52ef9f78c86bd94669d80b69db62d533ca3d3795dc8900c899",
    "bank120.txt": "2a2c3af8325988078577977cd1b81a5de739900942cdd1e231912dcbfd23552a",
    "bank250.txt": "5cfc8cc1b7fe1b7670301805f7984c2a290f9839a734f13fecbdc6e18984364c",
}


def confirm_bank(bank):
    if sha256(bank.read_bytes()).hexdigest() != BANK_DIGESTS[bank.name]:
        raise ValueError("the destination bank changed")


TOTAL = 317955 * 48629
SMALL_COUNT = 2458109929
FULL_COUNT = 15391228566
FOCUSED_COUNT = 15454049791
DIRECT_COUNT = 15459522293
WIDE_COUNT = TOTAL - 365215


def read_words(filename, size, digest):
    data = (HERE / filename).read_bytes()
    if filename.endswith(".xz.txt"):
        stream = lzma.LZMADecompressor(format=lzma.FORMAT_XZ)
        data = stream.decompress(base64.b64decode(b"".join(data.split()), validate=True),
                                 max_length=size * 20 + 1)
        if not stream.eof or stream.unused_data:
            raise ValueError("trailing or incomplete archive")
    if len(data) != size * 20 or sha256(data).hexdigest() != digest:
        raise ValueError(f"wrong word list in {filename}")
    return data


def get_seeds(mode):
    if mode == "small":
        return (HERE / "small.txt").read_bytes(), SMALL_COUNT
    data = read_words("middle.txt", 278269,
                      "c4dfe29e20c5cbd7c16b3fc6e1c33b0d17d11eb0baf4c47c415c37f195e2875a")
    if mode == "full":
        return data, FULL_COUNT
    data += read_words("focused.xz.txt", 236896,
                       "e252a588d3b6388bf4ca1909cf809290e85a7d293ed4deddc7061d707ff2bb21")
    if mode == "focused":
        return data, FOCUSED_COUNT
    data += read_words("direct.xz.txt", 187177,
                       "0e3f2d72ed953e9c57fdfda228d74c344a6cb250482034f1358973a29486dd1c")
    if mode == "direct":
        return data, DIRECT_COUNT
    data += read_words("joint505.xz.txt", 53130,
                       "e3b6fc6e5f4b580050c7800e3c1873dc5f80a27af50e28da2a97898bd773836b")
    if mode == "extended":
        data += read_words("second505.xz.txt", 61054,
                           "158f5de3ba35b107b54f6130011534b60531e3b4bbeafac2e146381a06fa3a60")
        return data, TOTAL - 190615
    if mode != "wide":
        raise ValueError("unknown seed set")
    return data, WIDE_COUNT


def verify_lower(bank):
    base = HERE.parents[2] / "certificates" / "erdos-743-parity"
    directory = bank.parent
    python = [sys.executable, "-IB"]
    if bank.name == "bank120.txt":
        subprocess.run([*python, directory / "verify_bank.py", base,
                        directory / "data120.txt", bank], check=True)
    else:
        inputs = [directory / "data120.txt", directory / "extra250.xz.txt"]
        if bank.name == "bank505.txt":
            inputs.append(directory / "extra505.xz.txt")
        merged = subprocess.check_output([*python, directory / "merge_extensions.py", *inputs])
        subprocess.run([*python, directory / "verify_frontier.py", base, "-", bank],
                       input=merged, check=True)
    confirm_bank(bank)


def compile_program(tmp, name):
    binary = tmp / name
    compiler = shlex.split(os.environ.get("CXX", "c++"))
    subprocess.run([*compiler, "-std=c++17", "-O3", "-pthread",
                    str(HERE / (name + ".cpp")), "-o", str(binary)], check=True)
    return binary


def compare_reports(raw, translator, expected):
    """Convert only after both programs have finished their independent work."""
    size = TOTAL - expected
    if len(raw) != 2 or any(len(t.splitlines()) != size for t in raw):
        raise ValueError("inconsistent gap list sizes")
    second = subprocess.check_output([translator, "--translate"], input=raw[1])

    def pairs(data):
        rows = sorted(tuple(map(int, line.split())) for line in data.splitlines())
        if len(rows) != size or any(not (0 <= x < 317955 and 0 <= y < 48629)
                                    for x, y in rows):
            raise ValueError("invalid gap list")
        if any(a == b for a, b in zip(rows, rows[1:])):
            raise ValueError("duplicate gap")
        return rows

    left = pairs(raw[0])
    if left != pairs(second):
        raise ValueError("gap lists differ")
    data = b"".join(f"{x} {y}\n".encode("ascii") for x, y in left)
    print("Readers agree on each remaining pair. SHA-256", sha256(data).hexdigest())
    return left


def diagnostics(stream, progress):
    if not progress:
        return stream.read()
    # Only the summary counters go to the terminal. Leave the full list
    # of missing pairs in memory for the comparison after both programs exit.
    data = bytearray()
    while True:
        line = stream.readline()
        if not line:
            break
        data.extend(line)
        if line == b"GAPS\n":
            data.extend(stream.read())
            break
        print(line.decode("ascii", "replace").rstrip(), file=sys.stderr, flush=True)
    return bytes(data)


def check_stream(tmp, bank, words, workers, expected, report=False, progress=False):
    replay = compile_program(tmp, "replay")
    separate = compile_program(tmp, "independent")
    subprocess.run([replay, "--controls"], check=True)
    subprocess.run([separate, "--controls"], check=True)
    # Never materialize the binary proof.
    cmd = [replay, bank, "-", str(workers), "--stream"]
    steps = []
    if bank.name == "bank250.txt":
        steps = [(278269, TOTAL - 32841231), (515165, FOCUSED_COUNT)]
    if bank.name == "bank505.txt":
        steps = [(702342, TOTAL - 714518), (755472, WIDE_COUNT)]
    if steps:
        cmd.extend(["--marks", *(str(n) for n, _ in steps)])
    verify = [separate, bank, str(expected)]
    if report:
        if TOTAL - expected > 500000:
            raise ValueError("sparse report requires at most 500,000 gaps")
        cmd.append("--gaps")
        verify.append("--gaps")

    # Drain both diagnostic streams concurrently, even while sending seeds.
    with ThreadPoolExecutor(max_workers=2) as readers:
        with subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE) as producer:
            with subprocess.Popen(verify, stdin=producer.stdout, stderr=subprocess.PIPE) as other:
                producer.stdout.close()
                logs = [readers.submit(diagnostics, p.stderr, progress) for p in (producer, other)]
                try:
                    with producer.stdin as pipe:
                        pipe.write(words)
                except BrokenPipeError:
                    pass  # Report both logs and check both exit codes below.
                first_code = producer.wait()
                other.wait()
                parts = [job.result().partition(b"GAPS\n") for job in logs]
    texts = [head.decode() for head, _, _ in parts]
    for t in texts:
        print(t.rstrip())
    if first_code or other.returncode:
        raise RuntimeError("replay failed")
    if steps:
        # Both readers count the union again at the two indicated positions.
        marks = re.findall(r"prefix complete rows \d+ columns \d+ certified pairs (\d+)", texts[1])
        if list(map(int, marks)) != [n for _, n in steps]:
            raise RuntimeError("wrong intermediate coverage")
        for size, n in steps:
            if not re.search(rf"^seeds {size} products .* missing {TOTAL-n}$", texts[0], re.M):
                raise RuntimeError("missing or inconsistent checkpoint")
    pattern = r"(?<!prefix )complete rows (\d+) columns (\d+) certified pairs (\d+)"
    totals = [re.findall(pattern, t) for t in texts]
    counts = [re.findall(r"products (\d+) outer (\d+) inner (\d+)", t) for t in texts]
    if not totals[0] or not counts[0] or not counts[1]:
        raise RuntimeError('missing totals')
    actual = int(totals[0][0][2])
    if (totals[0] != totals[1] or len(totals[0]) != 1 or
            actual != expected or counts[0][-1] != counts[1][-1]):
        raise RuntimeError("inconsistent replay totals")
    print(f"Readers agree on {actual:,} pairs, {TOTAL-actual:,} without a witness here")
    if report:
        if not all(marker for _, marker, _ in parts):
            raise RuntimeError("missing gap report")
        return compare_reports([data for _, _, data in parts], tmp / "ranks", expected)
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--small", dest="mode", action="store_const", const="small",
                       help="use four products")
    modes.add_argument("--focused", dest="mode", action="store_const", const="focused",
                       help="use the enlarged bank and the first targeted search")
    modes.add_argument("--direct", dest="mode", action="store_const", const="direct",
                       help="include joint searches and deeper sampling")
    modes.add_argument("--wide", dest="mode", action="store_const", const="wide",
                       help="use 505 destinations and the first 755,472 seeds")
    modes.add_argument("--extended", dest="mode", action="store_const", const="extended",
                       help="include the second joint search with 505 destinations")
    parser.set_defaults(mode="full")
    parser.add_argument("--gaps", action="store_true",
                        help="compare all remaining pairs too, for the 505-graph modes")
    parser.add_argument("--words", action="store_true",
                        help="only validate the seed trees, file digests and destination format")
    parser.add_argument("--progress", action="store_true",
                        help="print counters to stderr during a long run")
    parser.add_argument("--threads", type=int, default=2)
    parser.add_argument("--products-only", action="store_true",
                        help="assume the linked lower-order prerequisites, including the destination list")
    args = parser.parse_args()
    if args.gaps and (args.mode not in ("wide", "extended") or args.words):
        parser.error("--gaps needs --wide or --extended without --words")
    if not 1 <= args.threads <= 64:
        parser.error("choose 1 to 64 workers")
    size = {"extended": 505, "wide": 505, "direct": 250, "focused": 250}.get(args.mode, 120)
    bank = DESTINATIONS / f"bank{size}.txt"
    confirm_bank(bank)
    seeds, expected = get_seeds(args.mode)
    if args.words:
        with tempfile.TemporaryDirectory() as work:
            subprocess.run([compile_program(Path(work), "replay"), "--words", bank],
                           input=seeds, check=True)
        return
    if not args.products_only:
        verify_lower(bank)
    with tempfile.TemporaryDirectory() as work:
        tmp = Path(work)
        subprocess.run([compile_program(tmp, "ranks")], check=True)
        check_stream(tmp, bank, seeds, args.threads, expected, args.gaps, args.progress)
        confirm_bank(bank)


if __name__ == "__main__":
    main()
