"""Check a pair.cpp coverage matrix and count extra sufficient reductions."""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chain import recognize, vertices
from chain_check import catalogue


def popcount(i):
    return bin(i).count("1")


def fnv(data):
    out = 14695981039346656037
    for byte in data:
        out = ((out ^ byte) * 1099511628211) % 2**64
    return f"{out:016x}"


def strict_minus_leaf(n, t):
    """Test all single leaf deletions with the recognition theorem."""
    for v, a in enumerate(vertices(n, t)):
        if len(a) == 1:
            s = [(i-(i>v), j-(j>v)) for i, j in t if i != v and j != v]
            if recognize(n-1, s) is not None:
                return True
    return False


def inspect(header, data):
    n = header["n"]
    if not 6 <= n <= 15:
        raise ValueError("order")
    larger = catalogue(n)
    smaller = catalogue(n-1)
    r, c = len(larger), len(smaller)
    if r != header["larger"] or c != header["smaller"]:
        raise ValueError("catalogue")
    if len(data) != (r*c+7)//8 or data[-1] >> ((r*c-1) % 8 + 1):
        raise ValueError("matrix dimensions or padding")
    if fnv(data) != header["fnv1a64"]:
        raise ValueError("digest")

    strict = sum(1 << j for j, t in enumerate(smaller) if recognize(n-1, t) is not None)
    partners = [0]*n
    for j, t in enumerate(smaller):
        for a in vertices(n-1, t):
            partners[n-1-len(a)] |= 1 << j

    covered = first = second = degree = star_column = 0
    mask = 2**c-1
    for i, t in enumerate(larger):
        lo, hi = i*c, (i+1)*c
        row = (int.from_bytes(data[lo//8:(hi+7)//8], "little") >> (lo % 8)) & mask
        if i == 0 and row != strict:
            raise ValueError("star as larger tree")
        if bool(row & 1) != strict_minus_leaf(n, t):
            raise ValueError("star as smaller tree")
        star_column += row & 1
        direct = popcount(row)
        covered += direct
        if recognize(n, t) is not None:
            if row & strict != strict:
                raise ValueError("both trees strict")
            first += c-direct
            row = mask
        comp = 0
        for a in vertices(n, t):
            comp |= partners[len(a)]
        degree += popcount(comp)
        second += popcount(comp & ~row)
    if header["covered"] != covered or header["missing"] != r*c-covered:
        raise ValueError("population")
    return {"n": n, "total": r*c, "direct": covered,
            "star_row": popcount(strict), "star_column": star_column,
            "strict_larger_additional": first, "degree_match_total": degree,
            "degree_match_further": second, "union": covered+first+second,
            "remaining": r*c-covered-first-second}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("summary", type=Path)
    parser.add_argument("coverage", type=Path)
    args = parser.parse_args()
    header = json.loads(args.summary.read_text())
    print(json.dumps(inspect(header, args.coverage.read_bytes()), sort_keys=True))
