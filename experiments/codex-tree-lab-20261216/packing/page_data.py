"""Refresh or compare the five embedded certificate inputs for seventeen.html."""
import argparse
import base64
import gzip
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2] / "certificates" / "erdos-743-parity"
NAMES = ("hosts15", "extra16", "extra17", "rectangles", "splits")
START = '<script id="hosts" type="text/plain">'


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true", help="refresh the data block in place")
    args = ap.parse_args()
    page = HERE / "seventeen.html"
    head, rest = page.read_text(encoding="utf-8").split(START)
    block, tail = rest.split("</script>", 1)
    files = [(ROOT / (name + ".txt")).read_bytes() for name in NAMES]
    if args.write:
        raw = gzip.compress(b"\0".join(files), compresslevel=9, mtime=0)
        encoded = base64.b64encode(raw).decode("ascii")
        block = "\n" + "".join(encoded[i:i+128] + "\n" for i in range(0, len(encoded), 128))
    unpacked = gzip.decompress(base64.b64decode("".join(block.split()), validate=True))
    if unpacked.split(b"\0") != files:
        raise ValueError("the five inputs differ from the certificate")
    if args.write:
        page.write_text(head + START + block + "</script>" + tail, encoding="utf-8")
    print("PASS all five certificate inputs")


if __name__ == "__main__":
    main()
