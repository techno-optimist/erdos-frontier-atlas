"""All minimizers of the normalized tilted mean through 20 vertices."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from functools import lru_cache
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
CERT = HERE.parents[2] / "certificates" / "erdos-743-parity"
SIZES = range(3, 21)
PHASES = dict(zip(SIZES, [
    (2, 2), (3, 3), (5, 4), (6, 4), (9, 7), (11, 7), (15, 10),
    (16, 10), (19, 12), (24, 14), (25, 16), (29, 15), (33, 17),
    (36, 19), (38, 19), (44, 22), (49, 23), (51, 26)
]))


def count_trees(cap):
    """Independent counts by the tree dissymmetry identity.

    Count multisets of planted children by total size and length. A
    planted root has room for cap-1 children, an ordinary root for cap.
    Free trees = vertex-rooted + edge-rooted - directed-edge-rooted.
    """
    top = max(SIZES)
    a = [[0]*(top+1) for _ in range(top+1)]
    a[0][0] = 1
    planted = [0]*(top+1)
    answers = {}
    total = 0
    for n in range(1, top+1):
        count = planted[n] = sum(a[n-1][:cap])
        rooted = count + a[n-1][cap]
        ordered = sum(planted[i]*planted[n-i] for i in range(1, n))
        same = 0 if n % 2 else planted[n//2]
        total += rooted + (ordered + same)//2 - ordered
        answers[n] = total
        for i in range(top-n, -1, -1):
            for j in range(i+1):
                if not a[i][j]:
                    continue
                ways = 1
                for k in range(1, (top-i)//n + 1):
                    ways = ways*(count+k-1)//k
                    a[i+k*n][j+k] += a[i][j]*ways
    return answers


TOTAL = {(n, cap): total for cap in (20, 3)
         for n, total in count_trees(cap).items() if n in SIZES}


def check(ok, message):
    if not ok:
        raise ValueError(message)


def recount(n, word, cap):
    """Independent vertex deletion, indexed by induced vertex sets."""
    adj = [0] * n
    check(len(word) == n - 1, "wrong tree order")
    for i, char in enumerate(word, 1):
        j = int(char, 20)
        check(0 <= j < i, "invalid parent")
        adj[i] |= 1 << j
        adj[j] |= 1 << i
    check(all(bin(x).count("1") <= cap for x in adj), "over degree cap")

    @lru_cache(None)
    def visits(bits):
        if not bits:
            return (1,)
        v = bits.bit_length() - 1
        rest = bits ^ (1 << v)
        no = visits(rest)
        yes = visits(rest & ~adj[v])
        out = list(no) + [0] * (len(yes) + 1 - len(no))
        for i, c in enumerate(yes, 1):
            out[i] += c
        return tuple(out)

    return visits((1 << n) - 1)


def read(lines):
    groups = {cap: {} for cap in TOTAL}
    totals = {}
    for line in lines:
        if line.startswith("total "):
            _, top, cap, n = line.split()
            totals[int(top), int(cap)] = int(n)
            continue
        a, b = line.split(":")
        top, cap, n, j, *suffix = a.split()
        top, cap, n, j = map(int, (top, cap, n, j))
        check(1 <= n <= top and (n, j) not in groups[top, cap], "bad tree ID")
        word = "".join(suffix)
        p = tuple(map(int, b.split()))
        check(p == recount(n, word, cap), "rank polynomial disagrees")
        groups[top, cap][n, j] = word, p
    check(totals == TOTAL, "wrong catalogue sizes")
    return groups


def polynomial(p, q):
    """Sign of the first normalized mean minus the second, low powers first."""
    a, b = len(p) - 1, len(q) - 1
    raw = [0] * (a + b + 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            raw[i + j] += (i*b - j*a)*x*y
    while raw and not raw[-1]:
        raw.pop()
    while raw and not raw[0]:
        raw.pop(0)
    return tuple(raw)


def times(p, a, b):
    z = [0] * (len(p) + 1)
    for i, c in enumerate(p):
        z[i] += c*a
        z[i+1] += c*b
    return z


def transform(p, left, right):
    """Clear the denominator of p((a+b*t)/(c+d*t)), 0 < t < infinity."""
    a, b = left.numerator, right.numerator
    c, d = left.denominator - a, right.denominator - b
    h, g = [p[-1]], [1]
    for u in p[-2::-1]:
        g = times(g, c, d)
        h = [x + u*y for x, y in zip(times(h, a, b), g)]
    return h


def value(p, y):
    """Normalized mean at lambda=y/(1-y), using integer arithmetic."""
    n = y.numerator
    d = y.denominator - n
    f = t = 0
    for j, z in enumerate(p):
        term = z*n**j*d**(len(p)-1-j)
        f += term
        t += j*term
    return Q(t, (len(p)-1)*f)


def signed(p, y):
    a = y.numerator
    b = y.denominator - a
    v, power = 0, 1
    for c in reversed(p):
        v = v*a + power*c
        power *= b
    return v


def isolate(p, left, right):
    check(signed(p, left) < 0 < signed(p, right), "not a crossing")
    for _ in range(92):
        mid = (left + right)/2
        s = signed(p, mid)
        if s == 0:
            return mid, mid
        if s < 0:
            left = mid
        else:
            right = mid
    return left, right


def solve(group):
    pieces, cuts = [], []

    @lru_cache(None)
    def difference(i, j):
        p = polynomial(group[i][1], group[j][1])
        check(p, f"identical means need separate treatment for {i}, {j}")
        return p

    def split(nodes, left, right, depth):
        check(depth <= 80, "unresolved interval")
        mid = (left + right)/2
        # Split only where the minimizer is unique. For example,
        # lambda=1/(N-2) gives a tie at y=1/(N-1), sometimes dyadic.
        for _ in range(40):
            vals = {i: value(group[i][1], mid) for i in nodes}
            winner = min(nodes, key=vals.get)
            if list(vals.values()).count(vals[winner]) == 1:
                break
            mid = (left + mid)/2
        else:
            raise ValueError("unresolved tie")
        pool = [winner]
        for i in nodes:
            if i != winner:
                coeff = transform(difference(i, winner), left, right)
                if min(coeff) < 0:
                    pool.append(i)
        if len(pool) == 1:
            pieces.append((winner, winner, left, right))
            return
        if len(pool) == 2:
            i = pool[1]
            b = transform(difference(i, winner), left, right)
            signs = [z > 0 for z in b if z]
            changes = sum(x != y for x, y in zip(signs, signs[1:]))
            if changes == 1 and b[0]*b[-1] < 0:
                a, c = (i, winner) if b[0] < 0 else (winner, i)
                s, t = isolate(difference(a, c), left, right)
                cuts.append((a, c, s, t))
                pieces.append((a, c, left, right))
                return
        split(pool, left, mid, depth + 1)
        split(pool, mid, right, depth + 1)

    split(list(group), Q(0), Q(1), 0)
    for a, b in zip(pieces, pieces[1:]):
        check(a[1] == b[0] and a[3] == b[2], "boundary mismatch")
    return cuts


def report(top, cap, group):
    cuts = solve(group)
    names = [a for a, _, _, _ in cuts] + [cuts[-1][1]]
    check(len(names) == len(set(names)) == PHASES[top][int(cap == 3)], "unexpected phases")
    bounds = []
    for k, (a, b, s, t) in enumerate(cuts):
        check(names[k+1] == b and 0 < s <= t < 1, "incorrect order")
        check(k == 0 or cuts[k-1][3] < s, "overlapping brackets")
        lo, hi = s/(1-s), t/(1-t)
        check(hi-lo < Q(1, 10**22), "coarse bracket")
        bounds.append([str(lo), str(hi)])
    first = Q(1, min(cap, top-1) - 1)
    check(Q(bounds[0][0]) <= first <= Q(bounds[0][1]), "first switch")
    shapes = [{"n": i, "id": j, "parents": group[i, j][0], "ranks": group[i, j][1]}
              for i, j in names]
    print(f"PASS order <= {top}, degree <= {cap}, {TOTAL[top, cap]:,} trees, {len(group)} survivors, "
          f"{len(shapes)} distinct phases, {len(cuts)} switches")
    return {"trees": TOTAL[top, cap], "shapes": shapes, "bounds": bounds}


def controls():
    check(recount(4, "000", 3) == (1, 4, 3, 1), "star")
    check(recount(4, "012", 3) == (1, 4, 3), "path")
    check(value((1, 1), Q(1, 3)) == value((1, 4, 3, 1), Q(1, 3)), "known tie")
    check(transform((-1, 2), Q(1, 5), Q(1, 2)) == [-2, 1], "change of variable")
    try:
        solve({0: ("", (1, 1)), 1: ("", (1, 1))})
    except ValueError as err:
        check(str(err) == "unresolved tie", "wrong tie diagnostic")
    else:
        raise ValueError("unchecked identical means")


def run(cert):
    controls()
    with TemporaryDirectory() as tmp:
        exe = Path(tmp) / "screen"
        subprocess.run(["c++", "-O3", "-std=c++17", "-I", str(cert),
                        str(HERE / "screen.cpp"), "-o", str(exe)], check=True)
        result = subprocess.run([str(exe)], stdout=subprocess.PIPE, text=True, check=True)
    groups = read(result.stdout.splitlines())
    return {str(n): {str(d): report(n, d, groups[n, d]) for d in (20, 3)}
            for n in SIZES}


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--cert", type=Path, default=CERT)
    parser.add_argument("--write", action="store_true", help="refresh phases.json")
    parser.add_argument("--check-page", action="store_true")
    args = parser.parse_args()
    payload = json.dumps(run(args.cert.resolve()), separators=(",", ":"))
    path = HERE / "phases.json"
    if args.write:
        path.write_text(payload + "\n", encoding="ascii")
    check(path.read_text(encoding="ascii") == payload + "\n", "stale phases")
    if args.check_page:
        page = (HERE / "switches.html").read_text(encoding="utf-8")
        check(page.count('<script id="data" type="application/json">' + payload +
                         '</script>') == 1, "incorrect page data")
