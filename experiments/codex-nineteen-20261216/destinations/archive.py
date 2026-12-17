"""Move an extension as printable base64 of a standard XZ stream."""
import argparse
import base64
import hashlib
import lzma
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("pack", "unpack", "measure"))
    parser.add_argument("file", nargs="?", type=Path, help="Defaults to stdin")
    args = parser.parse_args()
    raw = args.file.read_bytes() if args.file else sys.stdin.buffer.read()
    if args.action == "unpack":
        text = lzma.decompress(base64.b64decode(b"".join(raw.split()), validate=True))
        payload = raw
    else:
        text = raw
        payload = base64.encodebytes(lzma.compress(text, preset=4))
        if lzma.decompress(base64.b64decode(payload)) != text:
            raise ValueError("failed to round-trip compressed proof")
    print("Expanded", len(text), "SHA256", hashlib.sha256(text).hexdigest(),
          "Encoded", len(payload), file=sys.stderr)
    if args.action == "pack":
        sys.stdout.buffer.write(payload)
    elif args.action == "unpack":
        sys.stdout.buffer.write(text)


if __name__ == "__main__":
    main()
