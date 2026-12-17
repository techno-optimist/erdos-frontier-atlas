"""Check a second degree inequality and optionally search the small integer box."""
from argparse import ArgumentParser
from itertools import product
from pathlib import Path
import base64
import lzma
import runpy

weights = (4, 2, 1, 0, 0, 1, 3, 4)


def extra_profile(path):
    data = lzma.decompress(base64.b64decode(b"".join(path.read_bytes().split()), validate=True))
    records = [row[2:] for row in data.splitlines() if row.startswith(b"U ")]
    if len(records) != 1:
        raise ValueError("expected one universal graph")
    h = list(map(int, records[0].split()))
    if not 15 <= len(h) <= 19:
        raise ValueError("unexpected order")
    h += [0] * (19-len(h))
    degree = [bin(x).count("1") for x in h]
    for v, row in enumerate(h):
        if not 0 <= row < 2**19 or (row>>v)&1:
            raise ValueError("vertex mask")
        if any((row>>u)&1 != (h[u]>>v)&1 for u in range(v)):
            raise ValueError("asymmetric edge")
        if v < 7:
            if (row | 1 << v) & 127 != 127 or degree[v] != 14-v:
                raise ValueError("clique degrees")
        elif row >= 128:
            raise ValueError("independent side")
    return tuple(degree[7:].count(i) for i in range(8))


def evaluate(p):
    return sum(x*y for x, y in zip(p, weights))


def separates(w, positive, negative):
    a,b,c,d,e,f,g,h = w
    def dot(p):
        return a*p[0]+b*p[1]+c*p[2]+d*p[3]+e*p[4]+f*p[5]+g*p[6]+h*p[7]
    hi = dot(negative[0])
    lo = dot(positive[0])
    if lo <= hi:
        return False
    for p in positive[1:]:
        x = dot(p)
        if x <= hi:
            return False
        lo = min(lo, x)
    return all(dot(p) < lo for p in negative[1:])


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--search", action="store_true", help="try all 5^8 weight vectors")
    parser.add_argument("--atlas", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args()
    cut = runpy.run_path(str(args.atlas / "fusion" / "cut" / "cut.py"))
    positive = cut["bank"](args.atlas / "destinations" / "bank505.txt")
    for name in ("ten0", "nine"):
        p = extra_profile(Path(__file__).resolve().parent / (name + ".xz.txt"))
        print(name, p, "score", evaluate(p))
        positive.add(p)
    negative = set()
    red, blue = {}, {}
    for r, b in sorted(cut["BOUNDS"]):
        if r not in red:
            red[r] = cut["records"](cut["radial"](r, 19))
        if b not in blue:
            blue[b] = cut["records"](cut["radial"](b, 17))
        profiles = {p for _, p in cut["scan"](red[r], blue[b], False)}
        negative.update(profiles)
        print(r, b, "profiles", len(profiles), "maximum", max(map(evaluate, profiles)))
    low, high = min(map(evaluate, positive)), max(map(evaluate, negative))
    print(len(positive), "destination profiles, minimum", low)
    print(len(negative), "candidate profiles, maximum", high)
    if len(cut["BOUNDS"]) != 8 or len(positive) != 32 or (low, high) != (24, 23):
        raise ValueError("degree test changed")
    if args.search:
        # Checking the likely tight comparisons first only changes run time.
        a = sorted(positive, key=evaluate)
        b = sorted(negative, key=evaluate, reverse=True)
        winners = [w for w in product(range(5), repeat=8) if separates(w, a, b)]
        if winners != [weights]:
            raise ValueError("different small separators")
        print("Unique separator among", 5**8, "nonnegative weight vectors bounded by four", weights)


if __name__ == "__main__":
    main()
