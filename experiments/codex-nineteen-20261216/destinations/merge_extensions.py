"""Merge successive text extensions, preserving graph numbers within each order."""
import argparse
import base64
import lzma
from pathlib import Path
import sys


def merge(paths, target):
    layers = {b"11": [], b"13": [], b"15": []}
    sentinel = None
    for path in paths:
        raw = path.read_bytes()
        if path.name.endswith(".xz.txt"):
            raw = lzma.decompress(base64.b64decode(b"".join(raw.split()), validate=True))
        rows = raw.splitlines()
        if not rows or not rows[-1].startswith(b"15 U "):
            raise ValueError(f"missing sentinel in {path}")
        last = rows.pop()
        if sentinel is not None and last != sentinel:
            raise ValueError(f"different sentinel in {path}")
        sentinel = last
        for line in rows:
            level, _ = line.split(b" ", 1)
            if level not in layers:
                raise ValueError(f"invalid order in {path}")
            layers[level].append(line)
    for k in (b"11", b"13", b"15"):
        for line in layers[k]:
            target.write(line + b"\n")
    target.write(sentinel + b"\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("extensions", type=Path, nargs="+")
    merge(parser.parse_args().extensions, sys.stdout.buffer)
