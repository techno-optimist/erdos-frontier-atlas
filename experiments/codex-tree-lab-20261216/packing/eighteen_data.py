"""Compare or refresh the embedded inputs in eighteen.html."""
import argparse
import base64
import gzip
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
CERT = HERE.parents[2] / "certificates" / "erdos-743-parity"
LOWER = ("hosts15", "extra16", "extra17", "rectangles", "splits")
UPPER = ("leaves18", "destinations", "crossing", "continued", "deeper", "harder", "islands")


def update(html, name, expected, write):
    tag = f'<script id="{name}" type="text/plain">'
    head, body = html.split(tag)
    block, tail = body.split("</script>", 1)
    # Keep existing compression and line breaks on a no-op refresh. The
    # certificate pins the uncompressed bytes, which are portable across zlib versions.
    if write:
        try:
            current = gzip.decompress(base64.b64decode("".join(block.split()), validate=True))
        except (ValueError, OSError, EOFError, zlib.error):
            current = None
    if write and current != expected:
        packed = gzip.compress(expected, compresslevel=9, mtime=0) if expected else b""
        encoded = base64.b64encode(packed).decode("ascii")
        block = "\n" + "".join(encoded[i:i+128] + "\n" for i in range(0, len(encoded), 128))
    value = base64.b64decode("".join(block.split()), validate=True)
    if gzip.decompress(value) != expected:
        raise ValueError(f"the embedded {name} differ from the inputs")
    return head + tag + block + "</script>" + tail


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true", help="update blocks in place")
    ap.add_argument("--hints", type=Path, help="optional output from hints18.cpp")
    args = ap.parse_args()
    page = HERE / "eighteen.html"
    html = page.read_text(encoding="utf-8")
    paths = [CERT / (n + ".txt") for n in LOWER] + [HERE / (n + ".txt") for n in UPPER]
    html = update(html, "hosts", b"\0".join(p.read_bytes() for p in paths), args.write)
    if args.hints is not None:
        html = update(html, "hints", args.hints.read_bytes(), args.write)
    if args.write:
        page.write_text(html, encoding="utf-8")
    print("PASS all twelve certificate inputs" + (" and search hints" if args.hints else ""))


if __name__ == "__main__":
    main()
