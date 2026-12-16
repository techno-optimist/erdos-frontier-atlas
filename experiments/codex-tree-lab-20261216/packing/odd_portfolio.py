"""Exact finite controls for odd-portfolio.md. Python 3.9+, standard library."""

from itertools import combinations
from random import Random


def check(ok):
    if not ok:
        raise ArithmeticError("Walecki portfolio check failed")


def phi(a):
    return a // 2 if a % 2 == 0 else -(a + 1) // 2


def pos(m, j, x):
    """Position on finite list before infinity."""
    a = (x - j) % (2 * m)
    return 2 * a if a < m else 2 * (2 * m - a) - 1


def label(m, j, a):
    check(0 <= a < 2 * m)
    return (j + phi(a)) % (2 * m)


def reflection(m, k):
    L = 2 * m + 1 - 2 * k
    return [[(label(m, j, a), label(m, j, a + L)) for a in range(2 * k - 1)]
            for j in range(m)]


def switch_range(m, k):
    return max(0, 4 * k - 2 * m - 1), 2 * k - 2


def geometry(m):
    N, n = 2 * m, 2 * m + 1
    pool = set(combinations(range(n), 2))
    check({(i if i % 2 == 0 else n - i) // 2
           for i in range(1, m + 1)} == set(range(1, m + 1)))
    for i in range(1, m + 1):
        j = (i if i % 2 == 0 else n - i) // 2
        for a in range(i // 2 + 1):
            for b in range((n - i) // 2 + 1):
                d = i - a + b
                check(2 * min(d, n - d) >= i)
                check(max(t if t % 2 == 0 else n - t for t in (d, a + b)) >= j)
    for j in range(m):
        finite = [label(m, j, a) for a in range(N)]
        check([pos(m, j, x) for x in finite] == list(range(N)))
        check(finite[::-1] == [label(m, j + m, a) for a in range(N)])
        path = [N, *finite, N]
        for x, y in zip(path, path[1:]):
            pool.remove(tuple(sorted((x, y))))
    check(not pool)
    edges = paths = 0
    for k in range(1, m + 1):
        allowed = {(x, y) for x, y in combinations(range(N), 2)
                   if m - k + 1 <= y - x <= m + k - 1}
        for row in reflection(m, k):
            check(len(row) == 2 * k - 1)
            for x, y in row:
                allowed.remove(tuple(sorted((x, y))))
                edges += 1
        check(not allowed)
        L = n - 2 * k
        # All finite pairs at this separation in rotation zero.
        pairs = [(label(m, 0, a), label(m, 0, a + 2 * k))
                 for a in range(N - 2 * k)]
        check(len(pairs) + 2 * k - 1 == n - 2)
        check(all((y - x) % N in (k, N - k) for x, y in pairs))
        lo, hi = switch_range(m, k)
        for a in range(lo, hi + 1):
            w, x, y = [label(m, 0, (a + t * L) % n) for t in range(3)]
            sign = 1 if a % 2 else -1
            check((y - w - sign * (a + m - 2 * k + 1)) % N == 0)
            check((x - y - sign * k) % N == 0)
            paths += 1
    return edges, paths


def positive_minor(m, k):
    """A principal cofactor of the summed variance matrix, scaled by q^2."""
    N = 2 * m
    matrix = [[0] * N for _ in range(N)]
    for row in reflection(m, k):
        degrees = [0] * N
        for x, y in row:
            for u in (x, y):
                degrees[u] += 1
                for v in (x, y):
                    matrix[u][v] += len(row)
        for u in range(N):
            for v in range(N):
                matrix[u][v] -= degrees[u] * degrees[v]
    check(all(sum(row) == 0 for row in matrix))
    # Fraction-free elimination on the leading minor. All pivots positive.
    prev = 1
    for t in range(N - 1):
        pivot = matrix[t][t]
        check(pivot > 0)
        for u in range(t + 1, N - 1):
            for v in range(t + 1, N - 1):
                x = matrix[u][v] * pivot - matrix[u][t] * matrix[t][v]
                check(x % prev == 0)
                matrix[u][v] = x // prev
        prev = pivot


def chains(m, seed):
    """Realize one full triple with two sets of 64 private rotations."""
    rng = Random(seed)
    N, n, length = 2 * m, 2 * m + 1, 64
    requests = rng.sample(range((m + 1) // 2, m + 1), 2 * length + 1)
    ks = []
    for i in requests:
        a = rng.randrange(1 + i // 2)
        b = rng.randrange(1 + (n - i) // 2)
        d = i - a + b
        ks.append((d if d % 2 == 0 else n - d) // 2)
    j = rng.randrange(m)
    a = rng.randrange(2 * ks[0] - 1)
    y, z = [label(m, j, t) for t in (a, a + n - 2 * ks[0])]
    u, v = rng.sample(range(N), 2)
    occupied = {u, v, y, z, (y - ks[length]) % N, (z - ks[2 * length]) % N}
    check(len(occupied) == 6)
    rotations = {j}
    unused = set(requests)
    active = [(requests[0], j, y, z)]
    inactive = []

    def build(start, end, offset):
        rows = range(offset, offset + length)
        parities = [0] * length
        shift = end - start
        for i in rows:
            k = ks[i]
            lo, hi = switch_range(m, k)
            shift += hi + m - 2 * k + 1
        parities[0] = shift % 2
        bases = []
        target = end - start
        for i, parity in zip(rows, parities):
            k = ks[i]
            lo, hi = switch_range(m, k)
            sign = 1 if parity else -1
            base = (lo if lo % 2 else lo + 1) if parity else hi
            bases.append((base, sign))
            target -= sign * (base + m - 2 * k + 1)
        check(target % 2 == 0)
        S = ((target // 2 - (3 * m + 1) // 2) % m) + (3 * m + 1) // 2
        for _ in range(1000):
            radius = m // (200 * length)
            q = [S // length + rng.randint(-radius, radius) for _ in range(length - 1)]
            q.append(S - sum(q))
            check(all(0 <= t < m // 16 for t in q))
            w = start
            vertices, chosen, moves = set(), set(), []
            for i, (base, sign), step in zip(rows, bases, q):
                k = ks[i]
                a = base + 2 * sign * step
                lo, hi = switch_range(m, k)
                check(lo <= a <= hi)
                rotation = (w - phi(a)) % m
                x0 = (w + sign * (a + m - 2 * k + 1)) % N
                mid = (x0 + sign * k) % N
                if rotation in chosen or rotation in rotations:
                    break
                if i == offset + length - 1:
                    check(x0 == end and mid == (end - k) % N)
                else:
                    if {x0, mid} & (occupied | vertices):
                        break
                    vertices.update((x0, mid))
                chosen.add(rotation)
                moves.append((requests[i], rotation, w, mid, x0))
                w = x0
            else:
                rotations.update(chosen)
                occupied.update(vertices)
                for row, rotation, w, mid, x0 in moves:
                    active.append((row, rotation, w, mid))
                    inactive.append((row, rotation, mid, x0))
                return
        raise ArithmeticError("chain attempt budget exceeded")

    build(u, y, 1)
    build(v, z, length + 1)
    check(len(rotations) == len(unused) == 129)
    table = dict(zip(requests, ks))
    for moves in (active, inactive):
        full = moves is active
        pool = occupied.copy() if full else occupied - {u, v}
        rows = unused.copy() if full else unused - {requests[0]}
        for row, rotation, a, b in moves:
            pool.remove(a)
            pool.remove(b)
            rows.remove(row)
            dist = (pos(m, rotation, a) - pos(m, rotation, b)) % n
            check(dist in (2 * table[row], n - 2 * table[row]))
        check(not pool and not rows)


if __name__ == "__main__":
    tests = [geometry(m) for m in range(1, 33)]
    print("reflection edges and switch positions", *map(sum, zip(*tests)))
    count = 0
    for m in range(17, 25):
        for k in range((m + 7) // 8, m + 1):
            positive_minor(m, k)
            count += 1
    print("positive variance cofactors", count)
    for m in (99999, 100000):
        for seed in range(20):
            chains(m, seed)
    print("two-chain switches checked in both modes", 40)
