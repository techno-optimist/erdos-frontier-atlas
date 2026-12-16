"""Finite controls for even-portfolio.md. Python 3.9+ standard library."""

from itertools import combinations, permutations, product
from math import factorial, isqrt
from pathlib import Path
from random import Random
from runpy import run_path

odd = run_path(str(Path(__file__).with_name("odd_portfolio.py")))
phi, label, pos = [odd[key] for key in ("phi", "label", "pos")]


def check(ok):
    if not ok:
        raise ArithmeticError("anchor check failed")


def vertex(m, j, a):
    a %= 2 * m + 1
    return 2 * m if a == 2 * m else label(m, j, a)


def small_layouts(m):
    p = 2 * m + 1
    x = p
    rows = range(m)
    cycles = [[vertex(m, j, a) for a in range(p)] for j in rows]
    count = 0
    choices = [(start, sign) for start in range(p) for sign in (-1, 1)]
    for rotations in permutations(rows):
        for cuts in product(choices, repeat=m):
            def get(i, d):
                start, sign = cuts[i]
                return cycles[rotations[i]][(start + d * sign) % p]

            anchors = {get(i, 0) for i in rows} | {get(0, 1)}
            if len(anchors) != m + 1:
                continue
            free = set(range(p)) - anchors
            paths = [[get(0, -1), get(0, 0), get(0, 1)],
                     [get(0, 0), x, *[get(0, j) for j in range(1, p)]]]
            for i in reversed(range(1, m)):
                short, long = i + 2, p - i
                arc = [get(i, j) for j in range(short - 1)]
                u = min(free - set(arc))
                free.remove(u)
                paths.extend([[u, x, *arc], [get(i, -j) for j in range(long + 1)]])
            paths.extend([[x, free.pop()], [p - 1]])
            check(sorted(map(len, paths)) == list(range(1, p + 2)))
            edges = set(combinations(range(p + 1), 2))
            for path in paths:
                check(len(path) == len(set(path)))
                for a, b in zip(path, path[1:]):
                    edges.remove(tuple(sorted((a, b))))
            check(not free and not edges)
            count += 1
    check(count == factorial(m) * (2 ** m) * p *
          factorial(p - 2) // factorial(p - m - 1))
    return count


def local_choices(m):
    p = 2 * m + 1
    count = 0
    for short in range(2, m + 2):
        long = p + 2 - short
        for A, B in product(range(short // 2 + 1), range(long // 2 + 1)):
            if short == 2:
                b = long - B
                a = A if A or b < p else 2
                check(b >= 2 and (a - 1) % p != (b - 1) % p)
            else:
                a, b = short - A, long - B
                if a - 2 + b == p:
                    b = 0
                check(a >= 2 and 0 < a - 2 + b < p)
                if A >= 3 and B:
                    for a, b in product((A, short - A), (B, long - B)):
                        check(a > 2 and b > 0 and 0 < a - 2 + b < p)
            check(min(a, short - a) == A and min(b, long - b) == B)
            count += 1
    return count


def chains(m, seed):
    rng = Random(seed)
    N, p, K = 2 * m, 2 * m + 1, 64
    short = rng.sample(range((24 * p + 99) // 100, (26 * p) // 100 + 1), 2 * K + 1)
    data = []
    for length in short:
        odds = range((10 * p + 99) // 100, 11 * p // 100)
        evens = range((23 * p + 99) // 100 + 1, 24 * p // 100 + 1)
        a, b = rng.choice(odds) | 1, rng.choice(evens) & ~1
        check(10 * p <= 100 * a <= 11 * p and 23 * p <= 100 * b <= 24 * p)
        check(2 * a <= length and 2 * b <= p + 2 - length)
        alpha, L = a - 2, a + b - 2
        data.append((alpha, b, L, (p - L) // 2))

    def row(i, j, t, direction):
        # Return actual rotation, anchor and roots, using the chosen orientation.
        alpha, b, L, k = data[i]
        return (i, j % m, vertex(m, j, t), vertex(m, j, t + direction * alpha),
                vertex(m, j, t - direction * b))

    def offsets(i):
        alpha, b, L, k = data[i]
        return (p - 2 * b - alpha) // 2, (p - alpha) // 2

    j = rng.randrange(m)
    alpha, b, L, k = data[0]
    t = rng.randrange(0, p - 1 - L, 2)
    center = row(0, j, t + alpha, -1)
    _, _, z0, y, z = center
    check(z0 == (z + b // 2) % N)
    roots = {y, z, (y - data[K][-1]) % N, (z - data[2 * K][-1]) % N}
    anchors = {z0, *((y - d) % N for d in offsets(K)),
               *((z - d) % N for d in offsets(2 * K))}
    check(len(roots) == 4 and len(anchors) == 5)
    u, v = rng.sample(range(N), 2)
    roots.update((u, v))
    check(len(roots) == 6)
    rotations = {j}
    active, inactive = [center], []

    def build(start, end, first):
        bases = []
        for i in range(first, first + K):
            alpha, b, L, k = data[i]
            hi = p - 2 - L - b
            bases.append((hi - hi % 2, -1))
        for parity in (0, 1):
            if parity:
                bases[0] = (p - 2 * data[first][2], 1)
            shift = end - start
            for i, (base, sign) in enumerate(bases, first):
                shift -= sign * (base + m - 2 * data[i][3] + 1)
            if shift % 2 == 0:
                break
        check(shift % 2 == 0)
        lower = (3 * m + 1) // 2
        total = lower + (shift // 2 - lower) % m
        for _ in range(200):
            radius = m // (200 * K)
            q = [total // K + rng.randint(-radius, radius) for _ in range(K - 1)]
            q.append(total - sum(q))
            check(all(0 <= j < m // 16 for j in q))
            w = start
            used, fixed, assigned = set(), set(), set()
            on, off = [], []
            for i, ((base, sign), delta) in enumerate(zip(bases, q), first):
                alpha, b, L, k = data[i]
                t = base + sign * 2 * delta
                check(p - 2 * L <= t <= p - 2 - L - b)
                j = (w - phi(t)) % N
                if j % m in rotations or j % m in assigned:
                    break
                assigned.add(j % m)
                a1, a2 = row(i, j, t + alpha, -1), row(i, j, t + L + b, 1)
                _, _, h1, left, mid = a1
                _, _, h2, right, middle = a2
                check(left == w and mid == middle and mid == (right + sign * k) % N)
                check((h1, h2) == tuple((right + sign * d) % N for d in offsets(i)))
                if i == first + K - 1:
                    check(right == end and mid in roots and h1 in anchors and h2 in anchors)
                else:
                    if {right, mid} & (roots | used) or {h1, h2} & (anchors | fixed):
                        break
                    used.update((right, mid))
                    fixed.update((h1, h2))
                on.append(a1)
                off.append(a2)
                w = right
            else:
                roots.update(used)
                anchors.update(fixed)
                rotations.update(assigned)
                active.extend(on)
                inactive.extend(off)
                return
        raise ArithmeticError("attempt budget exceeded")

    build(u, y, 1)
    build(v, z, 1 + K)
    check(len(anchors) == 4 * K + 1 and len(rotations) == 2 * K + 1)
    table = {}
    for moves in (active, inactive):
        remaining = roots.copy() if moves is active else roots - {u, v}
        available = anchors.copy()
        pending = rotations.copy() if moves is active else rotations - {center[1]}
        rows = set(range(1 + 2 * K)) if moves is active else set(range(1, 1 + 2 * K))
        for i, j, h, a, b in moves:
            rows.remove(i)
            available.remove(h)
            remaining.remove(a)
            remaining.remove(b)
            pending.remove(j)
            check(table.setdefault(i, j) == j)
            slot, x, y = [pos(m, j, label_id) for label_id in (h, a, b)]
            alpha, B, L, k = data[i]
            check(any((slot + direction * alpha) % p == x and
                      (slot - direction * B) % p == y for direction in (1, -1)))
        check(not remaining and not pending and not rows)


def simultaneous(m, a, b):
    # Full rows, with zero values at infinity, as in inequality (9).
    N, p = 2 * m, 2 * m + 1
    alpha = a - 2
    size = 2 * N
    matrix = [[0] * size for _ in range(size)]
    for j in range(m):
        degree = [0] * size
        for origin, direction in product(range(p), (1, -1)):
            labels = []
            for offset in (alpha, -b, 0):
                x = vertex(m, j, origin + direction * offset)
                if x != N:
                    labels.append(x if offset else N + x)
            for x in labels:
                degree[x] += 1
                for y in labels:
                    matrix[x][y] += 2 * p
        for x in range(size):
            for y in range(size):
                matrix[x][y] -= degree[x] * degree[y]

    # Restrict the two roles to separate zero sums. A nonsingular reduction
    # modulo one prime certifies nonsingularity over the rationals.
    prime = 1000003
    check(all(prime % d for d in range(2, isqrt(prime) + 1)))
    basis = [(i, N - 1) for i in range(N - 1)]
    basis += [(N + i, 2 * N - 1) for i in range(N - 1)]
    form = [[(matrix[i][j] - matrix[i][b0] - matrix[a0][j] + matrix[a0][b0]) % prime
             for j, b0 in basis] for i, a0 in basis]
    for i in range(len(form)):
        k = next(t for t in range(i, len(form)) if form[t][i])
        form[i], form[k] = form[k], form[i]
        inverse = pow(form[i][i], -1, prime)
        for t in range(i + 1, len(form)):
            factor = form[t][i] * inverse % prime
            for j in range(i, len(form)):
                form[t][j] = (form[t][j] - factor * form[i][j]) % prime
    return len(form)


if __name__ == "__main__":
    print("layout choices", sum(small_layouts(m) for m in range(2, 4)))
    print("pair profiles", sum(local_choices(m) for m in range(2, 24)))
    for m in (99999, 100000):
        for seed in range(24):
            chains(m, seed)
    print("anchored switches", 48)
    print("joint variance ranks", [simultaneous(50, a, b)
                                    for a, b in product((11, 14), (24, 54))])
