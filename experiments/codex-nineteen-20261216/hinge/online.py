"""Replay path and star strategies for the remainder of the order-19 proof."""
from pathlib import Path
from hashlib import sha256
import argparse
import base64
import lzma
import runpy
import subprocess

HERE = Path(__file__).resolve().parent
helpers = runpy.run_path(str(HERE / "path_prefix.py"))
need = helpers["need"]


def read_maps(raw):
    out = {}
    for row in raw.splitlines():
        a, b, word = row.split()
        key = helpers["pair"](a, b)
        need(key not in out, "repeated pair")
        need(len(word) == 57 and all(sorted(word[i:i+19]) == list(range(65, 84))
                                     for i in (0, 19, 38)), "bad placement")
        out[key] = word
    return out


def encode(maps):
    return b"".join(f"{i} {j} ".encode() + maps[i, j] + b"\n" for i, j in sorted(maps))


def recover(word, trees, move=0):
    """Recover all edges left by the two upper maps, in the proposed center order."""
    need(len(trees) == 38, "wrong catalogue entry")
    dest, red, blue = [tuple(ch-65 for ch in word[i:i+19]) for i in (0, 19, 38)]
    need(move in (0, 2, 3), "unknown complementary host")
    remaining = [0]*19
    for x in range(19):
        for y in range(x):
            used = ((trees[red[x]] >> red[y]) & 1) + ((trees[19+blue[x]] >> blue[y]) & 1)
            available = (y in (1, move)) if x == 17 else x+y < 19
            need(used <= int(available), "invalid upper assignment")
            if available and not used:
                remaining[dest[x]] |= 1 << dest[y]
                remaining[dest[y]] |= 1 << dest[x]
    need(all(v < 128 for v in remaining[7:]), "wrong cover")
    need(len(helpers["edges"](remaining)) == 56, "wrong number of remaining edges")
    return tuple(remaining)


def encode_type(rows, inner):
    """Center rows arrive in reverse star order."""
    size = len(rows)
    result = 0
    pos = 0
    for i in reversed(range(size)):
        for j in reversed(range(i)):
            if inner[i] >> j & 1:
                result |= 1 << pos
            pos += 1
    for j in range(max(rows).bit_length()):
        mask = sum(((r >> j) & 1) << i for i, r in enumerate(reversed(rows)))
        if mask:
            result += 1 << (pos + size*(mask-1))
    return result


def replay(maps, runner, size=4, observe=None):
    need(maps, "no placements")
    request = b"".join(f"{i} {j}\n".encode() for i, j in maps)
    response = subprocess.check_output([runner, "--trees", "/dev/stdin"], input=request)
    refs = response.splitlines()
    need(len(refs) == len(maps), "bad catalogue length")
    placements = {}
    for key, row in zip(maps, refs):
        word = maps[key]
        graph = recover(word, tuple(map(int, row.split())))
        placements[key] = [(graph, word)]
    # Check the actual edges again on every path/star branch, then
    # compare the remaining edges with an independently verified type.
    if size == 4:
        keys = (HERE / "keys.txt").read_bytes()
        need(sha256(keys).hexdigest() == "802a86d930a1767a1224ebe92a5b18797a577eefb3b520e18acd83e57a36b555", "different nine-host list")
        allowed = set(map(int, keys.split()))
    else:
        need(size == 5, "expected four or five centers")
        keys = (HERE / "keys11.txt").read_bytes()
        need(sha256(keys).hexdigest() == "7d51bc8965b59b7a05161aa406a3443bde920a38f94ea0e964ea4e2e97f4357f", "different eleven-host list")
        # Decode the clique flags and the 31 low-vertex multiplicities.
        allowed = {int(word[:3], 16) + sum(int(c, 16) << (10+5*k)
                                         for k, c in enumerate(word[3:]))
                   for word in keys.decode("ascii").split()}
        need(len(allowed) == 488, "wrong eleven-host count")
    tail = dict(key=encode_type, ONLINE=allowed, size=size, lexical=True)
    if observe is not None:
        tail["observe"] = observe
    helpers["play"](placements, runner, HERE.parent / "paths", tail)


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runner", type=Path, help="compiled weave_stream")
    parser.add_argument("--remaining", type=Path, help="also compare to the complement from union.py")
    parser.add_argument("instructions", type=Path, help="placement list, XZ in Base64")
    parser.add_argument("--bottom", type=int, choices=(9, 11), default=9, help="first unrestricted order")
    args = parser.parse_args()
    raw = lzma.decompress(base64.b64decode(args.instructions.read_bytes()))
    print("Placement digest", sha256(raw).hexdigest(), flush=True)
    maps = read_maps(raw)
    need(raw == encode(maps), "noncanonical input")
    if args.remaining:
        pairs = b"".join(f"{i} {j}\n".encode() for i, j in sorted(maps))
        need(pairs == lzma.decompress(args.remaining.read_bytes()), "different complement")
        print("Exact complement", len(maps), sha256(pairs).hexdigest(), flush=True)
    replay(maps, args.runner.resolve(), (args.bottom-1)//2)


if __name__ == "__main__":
    run()
