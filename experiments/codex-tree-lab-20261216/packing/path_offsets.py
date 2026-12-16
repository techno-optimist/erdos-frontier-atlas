"""Pack one arbitrarily rooted path at every size through an odd order."""
from collections import Counter
from functools import lru_cache
from itertools import product, combinations_with_replacement
from math import gcd
from pathlib import Path
from random import Random
import runpy
import sys

HERE = Path(__file__).resolve().parent
LIFTS = runpy.run_path(str(HERE / "rooted_lifts.py"))
RULES = runpy.run_path(str(HERE / "rooted_offsets.py"))
PATHS = runpy.run_path(str(HERE / "walecki.py"))


def check(ok):
    if not ok:
        raise ArithmeticError("invalid projected construction")


def norm(n, z):
    return min(z % n, (-z) % n)


@lru_cache(None)
def offsets(m, k):
    """All relative position pairs, recorded by distance and offset."""
    n = 2*m+1
    regular = [dict() for _ in range(m+1)]
    special = [dict() for _ in range(m+1)]
    for x in range(m):
        u, v = 2*x+1, 2*((x-k) % m)+1
        for w in (v, n-v):
            if u != w:
                regular[norm(n, u-w)][x] = u, w
        special[norm(n, u)][x] = 0, u
        special[norm(n, u)][(x+k) % m] = 0, u
    return regular, special


def search(distances):
    """Find a zero sum using at most one special request, one if k>0."""
    m = len(distances)
    for k in range((m+1)//2):
        regular, special = offsets(m, k)
        layers = [{(0, False): None}]
        for d in distances:
            layer = {}
            for state in layers[-1]:
                total, used = state
                for flag, choices in ((False, regular[d]), (True, special[d])):
                    if flag and used:
                        continue
                    for x, pos in choices.items():
                        new = (total+x) % m, flag or used
                        layer.setdefault(new, (state, x, pos))
            layers.append(layer)
            if not layer:
                break
        end = (0, True) if k or (0, False) not in layers[-1] else (0, False)
        if end not in layers[-1]:
            continue
        rows = []
        for layer in reversed(layers[1:]):
            end, x, pos = layer[end]
            rows.append((x, pos))
        check(end == (0, False))
        return k, list(reversed(rows))
    raise ValueError("no offset schedule")


def assign(deltas):
    """Assign each occurrence to its own cycle using Hall's theorem."""
    m = len(deltas)
    check(sum(deltas) % m == 0)
    rows = [-1] * m    # row of each displacement occurrence
    owner = [-1] * m   # occurrence currently using each target
    for j in range(m - 1):
        used = set(rows[:j])
        u, v = [x for x in range(m) if x not in used][:2]
        C = (u + v + deltas[j]) % m
        incoming = j
        for _ in range(m):
            y = (C - v) % m
            check((y - u) % m == deltas[incoming])
            old = owner[y]
            owner[y] = incoming
            rows[incoming] = u
            if old == -1:
                break
            u, v, incoming = v, rows[old], old
        else:
            raise ArithmeticError("Hall insertion failed")
    rows[-1], = set(range(m)) - set(rows[:-1])
    check(len(set(rows)) == len({(i+x) % m for i, x in zip(rows, deltas)}) == m)
    return rows


def cycles_for(distances, schedule=RULES["schedule"]):
    """Return (Hamilton cycle, first root position, second) for each pair."""
    m = len(distances)
    n = 2*m+1
    k, rows = schedule(distances)
    places = assign([x for x, _ in rows])
    positions = [None]*m
    for i, (_, pair) in zip(places, rows):
        positions[i] = pair
    if k:
        visits = Counter()
        signs = []
        for i, pair in enumerate(positions):
            bits = []
            for t in pair:
                x = LIFTS["projected"](m, i, t)
                bits.append(visits[x])
                visits[x] += 1
            signs.append(bits)
        cycles = LIFTS["lift"](m, k, positions, signs)
    else:
        # The ordinary Walecki ordering. At positions +/-(2x+1)
        # the labels are i+x and i+x+m modulo 2m.
        cycles = [[2*m] + [(i+(t//2 if t % 2 else -(t//2))) % (2*m)
                            for t in range(1, n)] for i in range(m)]
    check(len({cycles[i][v] for i, pair in enumerate(positions) for v in pair}) == 2*m)
    return [(cycles[i], *positions[i]) for i in places]


def orient(n, length, positions):
    """Choose endpoints for a complementary pair of paths."""
    a0, b0 = positions[length+1], positions[n-length+1]
    a = min(a0, length-a0)
    b = min(b0, n-length-b0)
    if not (a+b):
        a = length
    check(0 < a+b < n)
    return a, b, norm(n, a+b)


def pack(positions):
    """positions[i] is the zero-based index of the root in the path of order i."""
    n = len(positions)-1
    if n < 1 or not n % 2 or any(not 0 <= positions[i] < i for i in range(1, n+1)):
        raise ValueError("need one valid zero-based position per order, up to odd n")
    if n == 1:
        return {1: [0]}
    pairs = [orient(n, length, positions) for length in range(1, n//2+1)]
    layouts = cycles_for([d for a, b, d in pairs])
    paths = {}
    for length, ((a, b, d), (cycle, i, j)) in enumerate(zip(pairs, layouts), 1):
        sign = 1 if (j-i) % n == a+b else -1
        check((i+sign*(a+b)) % n == j and norm(n, j-i) == d)
        joint = i + sign*a
        for size, offset, step in ((length+1, a, -sign), (n-length+1, b, sign)):
            path = [cycle[(joint+step*t) % n] for t in range(size)]
            if positions[size] != offset:
                path.reverse()
            paths[size] = path
        check(paths[length+1][positions[length+1]] == cycle[i])
        check(paths[n-length+1][positions[n-length+1]] == cycle[j])
    return PATHS["finish"](positions, paths)


def test():
    total = 0
    for n in range(1, 12, 2):
        for roots in product(*(range((i+1)//2) for i in range(1, n+1))):
            pack([None, *roots])
            total += 1
    print("PASS", total, "root profiles up to reversal, odd orders through 11", flush=True)
    for name, schedule in (("rules", RULES["schedule"]), ("search", search)):
        distances = 0
        steps = Counter()
        for m in range(1, 10):
            for ds in combinations_with_replacement(range(1, m+1), m):
                n = 2*m+1
                layouts = cycles_for(ds, schedule)
                used, edges = set(), set()
                for (cycle, i, j), d in zip(layouts, ds):
                    check(norm(n, j-i) == d and sorted(cycle) == list(range(n)))
                    used.update([cycle[i], cycle[j]])
                    for a, b in zip(cycle, cycle[1:]+cycle[:1]):
                        edges.add((min(a, b), max(a, b)))
                check(len(used) == 2*m and len(edges) == n*m)
                k, _ = schedule(ds)
                steps["vertical" if not k else "unit" if gcd(m, k) == 1 else "nonunit"] += 1
                distances += 1
        print("PASS", name, distances, "distance multisets through n=19", dict(steps), flush=True)
    hall = 0
    for m in range(1, 8):
        for first in product(range(m), repeat=m-1):
            assign((*first, (-sum(first)) % m))
            hall += 1
    print("PASS", hall, "zero-sum lists through m=7")
    rng = Random(743)
    for n in range(3, 64, 2):
        for _ in range(5):
            pack([None] + [rng.randrange(i) for i in range(1, n+1)])
    print("PASS 155 more placements through n=63")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        test()
    else:
        request = [None] + [int(t) for t in sys.argv[1:]]
        answer = pack(request)
        for i in range(len(answer), 0, -1):
            print(i, "root", answer[i][request[i]], "path", *answer[i])
