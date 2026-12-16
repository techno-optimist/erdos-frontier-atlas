"""Row-wise anchor choices for K_(2m). See rooted-pairs.md. No dependencies."""
from functools import lru_cache
from itertools import product
from math import gcd
from pathlib import Path
from random import Random
from sys import argv
import runpy

TOOLS = runpy.run_path(str(Path(__file__).resolve().with_name("path_offsets.py")))
LIFTS = TOOLS["LIFTS"]
PATHS = TOOLS["PATHS"]


def check(ok):
    if not ok:
        raise ArithmeticError("mixed-anchor construction failed")


def fold(m, t):
    return min(t, 2*m + 1 - t)


def shift(m, t):
    return LIFTS["projected"](m, 0, t)


@lru_cache(None)
def terrace(m):
    """Extra projected order for an anchor at the middle position when m is odd."""
    r = m//2
    check(m == 2*r+1 and r >= 3)
    if r <= 5:
        sequence = {
            3: [0, 1, 2, 5, 3, 6, 4],
            4: [0, 1, 2, 5, 7, 3, 6, 8, 4],
            5: [0, 1, 2, 4, 7, 3, 8, 6, 9, 5, 10],
        }[r]
        j = m-2
    else:
        g = []
        n = r
        while n > 10:
            g.extend(x + (r-n)//2 for x in [n-2, 0, n-1, 2, n-3, 1])
            n -= 6
        tail = {
            5: [3, 0, 4, 2, 1],
            6: [4, 0, 5, 2, 1, 3],
            7: [5, 0, 6, 2, 3, 1, 4],
            8: [6, 0, 7, 2, 5, 1, 3, 4],
            9: [7, 0, 8, 2, 6, 1, 4, 3, 5],
            10: [8, 0, 9, 2, 7, 1, 5, 4, 6, 3],
        }[n]
        g.extend(x + (r-n)//2 for x in tail)
        check(sorted(g) == list(range(r)))
        check(sorted(abs(a-b) for a, b in zip(g, g[1:])) == list(range(1, r)))
        h = [x+r for x in g]
        sequence = h[2:] + g[::-1] + [2*r, h[1], h[0]]
        j = r-5
    check(sorted(sequence) == list(range(m)))
    lengths = [abs(a-b) for a, b in zip(sequence, sequence[1:])]
    check(sorted(min(z, m-z) for z in lengths) == sorted(list(range(1, r+1))*2))
    move = sequence[j]-sequence[r]
    check(gcd(move, m) == 1)
    check({(sequence[r+t]+move) % m for t in (-1, 1)}
          == {sequence[j+t] for t in (-1, 1)})
    return tuple(sequence)


def offers(m, p, h, left, right):
    """Possible (anchor position, other position) on the physical row."""
    n = 2*m
    a = (1 + left, 2*h + 1 - left)
    b = (n - right, 2*h + 1 + right)
    if p in a or n + 1 - p in a:
        fixed, others = (p if p in a else n + 1 - p), b
    elif n + 1 - p in b or p in b:
        fixed, others = (n + 1 - p if n + 1 - p in b else p), a
    else:
        raise ValueError(f"no position-{p} anchor for orders {2*h+1}, {n-2*h}")
    return [(fixed, t) for t in dict.fromkeys(others) if t != fixed]


def flag(m, p, fixed, other):
    """Allow one reflected interval of each relative sign in even m."""
    if m % 2 or fold(m, other) != m + 1 - p:
        return 0
    return 1 if (fixed > m) == (other > m) else 2


def choices(m, p, options):
    """All reachable variable sums. A pair of compatible mirror hits is allowed."""
    layers = [{(0, 0): None}]
    for row in options:
        layer = {}
        for fixed, other in row:
            bit = flag(m, p, fixed, other)
            d = shift(m, other)
            for previous in layers[-1]:
                total, mask = previous
                if not mask & bit:
                    key = ((total + d) % m, mask | bit)
                    layer.setdefault(key, (previous, fixed, other))
        layers.append(layer)
    return layers


def schedule(m, p, options, full):
    anchored = fold(m, full) == p
    if 2*p == m+1 and m > 1:
        if not anchored:
            raise ValueError("a central projected anchor requires a spanning anchor")
        order = terrace(m)
        marks = [(full, 0)] + [row[0] for row in options]
        d = [0] + [order[fold(m, v)-1] for _, v in marks[1:]]
        d[0] = -sum(d) % m
        return TOOLS["assign"](d), marks
    layers = choices(m, p, options)
    for state in layers[-1]:
        dummy = -state[0] % m
        if anchored or dummy == shift(m, full):
            break
    else:
        raise ValueError("the displacement test did not certify this input")
    d = [dummy] + [None] * (m-1)
    marks = [(full, 0) if anchored else (0, full)] + [None] * (m-1)
    for h in range(m-1, 0, -1):
        state, fixed, other = layers[h][state]
        marks[h] = (fixed, other)
        d[h] = shift(m, other)
    return TOOLS["assign"](d), marks


def lift(m, p, starts, marks):
    """First and second coordinates of marks require signs 0 and 1, respectively."""
    n = 2*m
    occurrences = bytearray(m*m)
    specs, equations = [], {}
    for i, (fixed, other) in zip(starts, marks):
        if 2*p == m+1 and m > 1:
            path = [(i+x) % m for x in terrace(m)]
        else:
            path = [LIFTS["projected"](m, i, j) for j in range(1, m + 1)]
        edges = []
        for a, b in zip(path, path[1:]):
            key = min(a, b) * m + max(a, b)
            edges.append((key, occurrences[key]))
            occurrences[key] += 1
        specs.append((path, edges))
        if not fixed or not other:
            continue
        lo, hi = sorted((fold(m, fixed), fold(m, other)))
        bit = 1 ^ (fixed > m) ^ (other > m)
        keys = []
        for key, complement in edges[lo-1:hi-1]:
            keys.append(key)
            bit ^= complement
        if not keys:
            check(not bit)
        else:
            # An interval repeated in reverse has to give the very same equation.
            mask = tuple(keys if keys[0] <= keys[-1] else reversed(keys))
            check(equations.setdefault(mask, bit) == bit)
    check(all(c in (0, 2) for c in occurrences))
    values = LIFTS["tree_solve"](m, list(equations.items()))
    for (fixed, other), (path, edges) in zip(marks, specs):
        changes = [0]
        for key, complement in edges:
            changes.append(changes[-1] ^ values[key] ^ complement)
        t = fixed or other
        start = (not fixed) ^ changes[fold(m, t)-1] ^ (t > m)
        first = [v + m * (start ^ z) for v, z in zip(path, changes)]
        row = first + [(x + m) % n for x in first[::-1]]
        check(not fixed or row[fixed-1] < m)
        check(not other or row[other-1] >= m)
        yield row


def pack(positions, p=1):
    """Input indexed by order starting at one. Each prescribed position starts at zero."""
    n = len(positions)-1
    m = n//2
    check(n == 2*m and 1 <= p <= m)
    check(all(0 <= positions[j] < j for j in range(1, n+1)))
    options = [offers(m, p, h, positions[2*h+1], positions[n-2*h])
               for h in range(1, m)]
    if 2*p == m+1 and m in (3, 5):
        result = PATHS["even_roots"](positions)
        check(result is not None)
        return result
    starts, marks = schedule(m, p, options, positions[n]+1)
    answer = {}
    for h, row in enumerate(lift(m, p, starts, marks)):
        s, t = sorted(marks[h])
        check(s < t and s <= 2*h+1 <= t)
        if h:
            piece = row[:2*h+1]
            answer[len(piece)] = piece if positions[len(piece)] == s-1 else piece[::-1]
        piece = row[2*h:]
        answer[len(piece)] = piece if positions[len(piece)] == t-1-2*h else piece[::-1]
    return PATHS["finish"](positions, answer)


def all_endpoints(m):
    """Union of the two endpoint families, exactly once up to path reversal."""
    profile = [0] * (2*m+1)
    pairs = []
    for h in range(1, m):
        pairs.append([(0, t) for t in range(m-h)] + [(s, 0) for s in range(1, h+1)])
    for rows in product(*pairs):
        centered = False
        for h, (s, t) in enumerate(rows, 1):
            profile[2*h+1], profile[2*m-2*h] = s, t
            centered |= s == h
        for full in range(1 if centered else m):
            profile[-1] = full
            yield profile


def self_test():
    total = 0
    for m in range(1, 7):
        cases = 0
        for pos in all_endpoints(m):
            pack(pos)
            cases += 1
        check(cases == m**(m-1) + (m-1)**m)
        total += cases
    print("endpoint union through n=12", total)

    # Check the complete set of reachable residues at the first larger even m.
    m = 8
    pairs = []
    for h in range(1, m):
        roots = [(0, t) for t in range(m-h)] + [(s, 0) for s in range(1, h)]
        pairs.append([offers(m, 1, h, s, t) for s, t in roots])

    @lru_cache(None)
    def walk(h, live):
        if h == m-1:
            check({z for z, mask in live} == set(range(m)))
            return 1
        answer = 0
        for row in pairs[h]:
            possible = set()
            for fixed, other in row:
                bit = flag(m, 1, fixed, other)
                d = shift(m, other)
                for z, mask in live:
                    if not mask & bit:
                        possible.add(((z+d) % m, mask | bit))
            answer += walk(h+1, frozenset(possible))
        return answer

    count = walk(0, frozenset([(0, 0)]))
    check(count == (m-1)**(m-1))
    print("all noncentered pair profiles at n=16, every full-root offset", count)

    # This list needs two mirror flags under the endpoint convention.
    sample = [None, 0, 0, 0, 0, 0, 0, 0, 2, 2, 0, 4, 5]
    opts = [offers(6, 1, h, sample[2*h+1], sample[12-2*h]) for h in range(1, 6)]
    states = choices(6, 1, opts)[-1]
    check({mask for z, mask in states if z == -shift(6, 6) % 6} == {3})
    pack(sample)
    print("two mirror flags required at n=12")

    middle = 0
    for m in (3, 5):
        p = (m+1)//2
        rows = []
        for h in range(1, m):
            pairs = []
            for a, b in product(range(h+1), range(m-h)):
                if any(fold(m, q) == p for q in (a+1, 2*h+1-a, b+1, 2*m-2*h-b)):
                    pairs.append((a, b))
            rows.append(pairs)
        for profile in product(*rows):
            pos = [0]*(2*m+1)
            pos[-1] = p-1
            for h, (a, b) in enumerate(profile, 1):
                pos[2*h+1], pos[2*m-2*h] = a, b
            pack(pos, p)
            middle += 1
    print("all small central cases at n=6,10", middle)

    for m in range(7, 302, 2):
        terrace(m)
    print("translated triples at all odd class counts from 7 to 301")

    rng = Random(20261216)
    total = 0
    for m in [*range(2, 30), 32, 43, 60, 81, 100]:
        for p in sorted({1, 2, m, m-1, m//2, (m+1)//2, rng.randint(1, m)}):
            for trial in range(4):
                pos = [rng.randrange(max(1, j)) for j in range(2*m+1)]
                for h in range(1, m):
                    a, b = 2*h+1, 2*m-2*h
                    seats = [(j, q) for j in (a, b) for q in (p, 2*m+1-p) if j >= q]
                    j, q = rng.choice(seats)
                    pos[j] = rng.choice((q-1, j-q))
                    if p == 1 and trial and pos[a] == h:
                        pos[a] = 0
                t = min((p-1)//2, (m-p)//2)
                if not trial or 2*p == m+1 or (p > 1 and t*(t+1)//2 < m-1):
                    pos[-1] = rng.choice((p-1, 2*m-p))
                pack(pos, p)
                total += 1
    print("additional seeded placements", total)


if __name__ == "__main__":
    if len(argv) > 1:
        print(pack([None] + [int(z) for z in argv[1:]]))
    else:
        self_test()
