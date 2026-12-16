"""Verify the surviving anchor record for a split graph on the score-23 boundary."""
from argparse import ArgumentParser
from pathlib import Path
import runpy


def detailed_records(c, red, blue, x, goal):
    """Refine cut.scan at one labelled four-clique of anchors."""
    i, j, a, b = x
    if (a, b) != (8, 9) or c["CLIQUE"] != 63:
        raise ValueError("expected a four-clique")
    host = tuple(18-min(v, 9) for v in range(11) if v not in x)
    out = set()
    for edges in red:
        for ra, rb, rd, rc, rl in red[edges]:
            for ta, tb, td, tc, tl in blue.get(edges ^ 63, ()):
                if ra + ta != 8-i or rb + tb != 8-j:
                    continue
                degrees = tuple(18-v-r-t for v, r, t in zip(x, rd, td))
                if min(degrees) < 0 or max(degrees) > 7 or degrees[3] > 6:
                    continue
                if not c["clique_degrees"](host, rc, tc):
                    continue
                for low in c["low_degrees"](i, j, rl, tl):
                    if c["profile"](degrees + low) == goal:
                        out.add((edges, rd, td, rc, tc, rl, tl, degrees, low))
    return out


def main():
    here = Path(__file__).resolve().parent
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--atlas", type=Path, default=here.parent)
    args = parser.parse_args()
    c = runpy.run_path(str(args.atlas / "fusion" / "cut" / "cut.py"))
    spread = runpy.run_path(str(here / "spread.py"))
    goal = spread["extra_profile"](here / "break0.xz.txt")
    if goal != (2,2,2,2,0,2,1,1) or spread["evaluate"](goal) != 23:
        raise ValueError("unexpected profile")
    print("destination", goal, "points", spread["evaluate"](goal))
    hits = {}
    for r, b in sorted(c["BOUNDS"]):
        red = c["records"](c["radial"](r, 19))
        blue = c["records"](c["radial"](b, 17))
        before = {x for x, p in c["scan"](red, blue, False) if p == goal}
        after = {x for x, p in c["scan"](red, blue, True) if p == goal}
        print(r, b, "anchor sets before", len(before), "after", len(after))
        for x in after:
            hits[r,b,x] = (red, blue)
    x = (5,7,8,9)
    key = ("222222", "4332", x)
    if set(hits) != {key}:
        raise ValueError("expected exactly one pair and one anchor set")
    red, blue = hits[key]
    records = detailed_records(c, red, blue, x, goal)
    if len(records) != 1:
        raise ValueError("expected exactly one detailed record")
    edges, rd, td, rc, tc, rl, tl, degrees, low = records.pop()
    red_edges = {(x[i],x[j]) for k,(i,j) in enumerate(c["EDGES"]) if edges>>k&1}
    neighbours = sum(bool(mask&2) for mask, degree in rl)
    if red_edges != {(5,7),(5,9),(7,8)} or rd != (6,3,1,3) or neighbours != 1:
        raise ValueError("unexpected constraints at the red hubs")
    print("anchors", x, "remaining degrees", degrees, "other degrees", low)
    print("red anchor degrees", rd, "edges", sorted(red_edges))
    print("red links from 7 to labels 11 through 18", neighbours)


if __name__ == "__main__":
    main()
