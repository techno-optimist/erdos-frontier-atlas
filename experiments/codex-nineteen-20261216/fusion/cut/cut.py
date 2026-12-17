"""Necessary degree conditions for a split residual after two odd trees."""
from argparse import ArgumentParser
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, permutations
from pathlib import Path


def require(condition, msg):
    if not condition:
        raise ValueError(msg)


def profile(values):
    return tuple(values.count(i) for i in range(8))


def bank(path):
    rows = path.read_text(encoding='ascii').splitlines()
    require(len(rows) == 505, "expected 505 destinations")
    profiles = set()
    for line in rows:
        row = list(map(int, line.split()))
        require(7 <= len(row) <= 19, "bad row length")
        row.extend([0] * (19 - len(row)))
        for v, mask in enumerate(row):
            require(0 <= mask < 1 << 19 and not (mask >> v & 1), "bad adjacency")
            for w in range(v):
                require((mask >> w & 1) == (row[w] >> v & 1), "asymmetry")
            if v < 7:
                require((mask | 1 << v) & 127 == 127, "missing clique edge")
                require(bin(mask).count("1") == 14 - v, "wrong degree in clique")
            else:
                require(mask < 128, "edge outside clique")
        profiles.add(profile([bin(mask).count("1") for mask in row[7:]]))
    return profiles


def radial(code, order):
    """A centre with len(code) hubs and the given number of leaves per hub."""
    require(order in (17, 19), "bad tree order")
    g = [set() for _ in range(19)]
    def edge(u, v):
        g[u].add(v)
        g[v].add(u)
    leaf = len(code) + 1
    for hub, digit in enumerate(code, 1):
        edge(0, hub)
        for _ in range(int(digit, 16)):
            edge(hub, leaf)
            leaf += 1
    require(leaf == order, "wrong tree size")
    return g


def sorted_tuple(values):
    return tuple(sorted(values))


def orientations(g, x):
    """All orientations of the components of g minus x as C or L."""
    # A low vertex is recorded by (indicator at x[0], x[1], ..., full degree).
    # No two low vertices are adjacent, so their identities can be discarded.
    rest = set(range(19)) - set(x)
    states = {((), ())}
    while rest:
        sides = [[], []]
        queue = [(rest.pop(), 0)]
        for v, side in queue:
            sides[side].append(v)
            for w in g[v] & rest:
                rest.remove(w)
                queue.append((w, 1 - side))
        next_states = set()
        for side in (0, 1):
            c = tuple(len(g[v]) for v in sides[side])
            l = tuple(tuple(int(u in g[v]) for u in x) + (len(g[v]),)
                      for v in sides[1 - side])
            for old_c, old_l in states:
                if len(old_c) + len(c) <= 7 and len(old_l) + len(l) <= 8:
                    next_states.add((sorted_tuple(old_c + c), sorted_tuple(old_l + l)))
        states = next_states
    return states


EDGES = tuple(combinations(range(4), 2))
# Last bit stands for the edge between the third and fourth anchors.
CLIQUE, DIAMOND = 63, 31


def records(g):
    """Group signatures by the edges on the four ordered anchors."""
    result = defaultdict(set)
    for x in combinations(range(19), 4):
        if sum(x[a] in g[x[b]] for a, b in EDGES) not in (2, 3):
            continue
        for core, lows in orientations(g, x):
            # Vertex 18 belongs to L and misses the 17-tree.
            if not g[18] and not any(row[4] == 0 for row in lows):
                continue
            links = tuple(sum(row[a] for row in lows) for a in range(4))
            for a, b, c, d in permutations(range(4)):
                if links[c] or links[d]:
                    continue
                y = x[a], x[b], x[c], x[d]
                edges = sum(1 << bit for bit, (u, v) in enumerate(EDGES)
                            if y[u] in g[y[v]])
                if edges & 32 and bin(edges).count("1") != 3:
                    continue
                low = sorted_tuple((row[a] + 2 * row[b], row[4]) for row in lows)
                deg = tuple(len(g[v]) for v in y)
                result[edges].add((links[a], links[b], deg, core, low))
    return result


@lru_cache(maxsize=4096)
def clique_degrees(host, r, t):
    """Can these two degree lists leave exactly 8, ..., 14 on C?"""
    def assign(R, T, used):
        if not R:
            return True
        h = host[len(R) - 1]
        for a, x in enumerate(R):
            if a and x == R[a - 1]:
                continue
            for b, y in enumerate(T):
                if b and y == T[b - 1]:
                    continue
                k = h - x - y
                if 8 <= k <= 14 and not (used >> k & 1):
                    if assign(R[:a] + R[a + 1:], T[:b] + T[b + 1:], used | 1 << k):
                        return True
        return False
    return assign(r, t, 0)


@lru_cache(maxsize=4096)
def low_degrees(i, j, r, t):
    """Assign the slots of host degree 1 to 8. Return residual multisets."""
    out = set()
    def assign(R, T, values):
        if not R:
            out.add(sorted_tuple(values))
            return
        slot = len(values) + 1
        need = (slot > i) + 2 * (slot > j)
        for a, (m, x) in enumerate(R):
            if (a and R[a] == R[a - 1]) or (m & ~need):
                continue
            for b, (n, y) in enumerate(T):
                if (b and T[b] == T[b - 1]) or n != (need ^ m):
                    continue
                k = slot - x - y
                if 0 <= k <= 7:
                    assign(R[:a] + R[a + 1:], T[:b] + T[b + 1:], values + (k,))
    assign(r, t, ())
    return out


def scan(red, blue, with_clique):
    """Yield all surviving profiles with the anchor labels (up to twins)."""
    for shape, last in ((CLIQUE, 8), (DIAMOND, 9)):
        for edges in red:
            if edges & ~shape:
                continue
            for ra, rb, rd, rc, rl in red[edges]:
                for ta, tb, td, tc, tl in blue.get(shape ^ edges, ()):
                    i, j = 8 - ra - ta, 8 - rb - tb
                    if not 0 <= i < j < last:
                        continue
                    x = (i, j, 8, 9) if shape == CLIQUE else (i, j, 9, 10)
                    deg = tuple(18 - min(v, 9) - a - b for v, a, b in zip(x, rd, td))
                    if min(deg) < 0 or max(deg) > 7 or (shape == CLIQUE and deg[3] > 6):
                        continue
                    if with_clique:
                        host = tuple(18 - min(v, 9) for v in range(11) if v not in x)
                        if not clique_degrees(host, rc, tc):
                            continue
                    for low in low_degrees(i, j, rl, tl):
                        yield x, profile(deg + low)


def shapes(edges, cap=15):
    if not edges:
        yield ""
    for leaves in range(1, min(cap, edges - 1) + 1):
        for rest in shapes(edges - leaves - 1, leaves):
            yield format(leaves, "x") + rest


def catalogue(n):
    return {s: records(radial(s, n)) for s in shapes(n - 1) if len(s) >= 2}


def extremes(p):
    return p[0] + p[1], p[6] + p[7]


def pairs(rows):
    return {(r, t) for r, codes in rows.items() for t in codes.split()}


BOUNDS = pairs({
    "111111111": "3333",
    "222222": "32222 3333 4332",
    "33322": "32222 3333",
    "33331": "32222 3333",
})
PROFILE = pairs({
    "222222": "4422 4431",
    "322221": "3333",
    "33322": "4332",
    "4442": "d1",
    "e2": "3333",
    "f1": "3333 4332 4422",
})
WITH_CLIQUE = pairs({
    "111111111": "4332 4422 4431 832 841 922 931",
    "33331": "11111111",
    "4433": "d1",
})


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("bank", nargs="?", type=Path,
                        default=Path(__file__).resolve().parents[2] / "destinations/bank505.txt")
    parser.add_argument("--all", action="store_true", help="scan all 4,698 pairs")
    args = parser.parse_args()
    profiles = bank(args.bank)
    require(len(profiles) == 30, "bank profile count changed")
    minimum = min(2*a + b for a, b in map(extremes, profiles))
    require(minimum == 11, "bank inequality failed")
    print(f"505 destinations, {len(profiles)} profiles, minimum 2a+b = {minimum}")
    claimed = BOUNDS | PROFILE | WITH_CLIQUE
    require(len(claimed) == 26, "pair list changed")
    if args.all:
        red, blue = catalogue(19), catalogue(17)
        require((len(red), len(blue)) == (87, 54), "catalogue size mismatch")
        fail = {(r, t) for r in red for t in blue
                if not any(p in profiles for _, p in scan(red[r], blue[t], True))}
        require(fail == claimed, "different exclusions in full scan")
        print(f"87 x 54 pairs, {len(fail)} excluded by the degree test")
    else:
        red = {r: records(radial(r, 19)) for r in {a for a, _ in claimed}}
        blue = {t: records(radial(t, 17)) for t in {b for _, b in claimed}}
    print("R T | profiles before and after clique test | max a,b before | reason")
    for r, t in sorted(claimed):
        candidates = set(scan(red[r], blue[t], False))
        prior = {p for _, p in candidates}
        after = {p for _, p in scan(red[r], blue[t], True)}
        require(after and after <= prior, "inconsistent degree tests")
        require(profiles.isdisjoint(after), f"found a profile for {r}, {t}")
        a, b = (max(v) for v in zip(*map(extremes, prior)))
        if (r, t) in BOUNDS:
            require(a <= 4 and b <= 2, "inequality failed")
            reason = "bounds"
        elif (r, t) in PROFILE:
            require(profiles.isdisjoint(prior), "profile failure")
            reason = "profile"
        else:
            require(profiles & prior, "clique check unnecessary")
            reason = "clique"
        print(r, t, "|", len(prior), len(after), "|", a, b, "|", reason)
        if (r, t) == ("222222", "3333"):
            require({x for x, _ in candidates} ==
                    {(6, 7, 8, 9), (7, 8, 9, 10), (6, 8, 9, 10), (5, 7, 9, 10)},
                    "unexpected anchor sets")


if __name__ == "__main__":
    main()
