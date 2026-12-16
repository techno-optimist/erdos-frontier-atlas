"""Rooted path decompositions. See walecki.md. No dependencies."""

from itertools import combinations, product
from math import factorial, isqrt, prod
from random import Random
from sys import argv


def check(ok):
    if not ok:
        raise ArithmeticError("invalid rooted path decomposition")


def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n) + 1))


def verify(positions, paths):
    """positions[k] indexes the prescribed root in the k-vertex path."""
    n = len(positions) - 1
    check(set(paths) == set(range(1, n + 1)))
    unused = set(combinations(range(n), 2))
    roots = set()
    for k, path in paths.items():
        check(len(set(path)) == len(path) == k and 0 <= positions[k] < k)
        roots.add(path[positions[k]])
        for a, b in zip(path, path[1:]):
            unused.remove((a, b) if a < b else (b, a))
    check(not unused and roots == set(range(n)))


def finish(positions, paths):
    free, = set(range(len(positions) - 1)) - {
        path[positions[k]] for k, path in paths.items()
    }
    paths[1] = [free]
    verify(positions, paths)
    return paths


def seats(p, shifts, excluded):
    """Exact finite search with optional per-pair forbidden first seats."""
    m = len(shifts)
    check(p == 2 * m + 1 and prime(p) and p > 2 and len(excluded) == m)
    check(all(0 < d < p for d in shifts))
    # If all but one displacement equal 1, delete the special pair
    # and leave one point of the odd residual arc for the singleton.
    if not any(excluded) and shifts.count(1) >= m - 1:
        i = next((j for j in range(m) if shifts[j] != 1), 0)
        d = shifts[i]
        unused = iter([*range(1, d - 1, 2), *range(d + 1, p - 1, 2)])
        return [0 if j == i else next(unused) for j in range(m)]

    allowed = []
    for d, ban in zip(shifts, excluded):
        check(len(ban) <= 2 and set(ban) <= set(range(p)))
        allowed.append([(x, (1 << x) | (1 << ((x + d) % p)))
                        for x in range(p) if x not in ban])
    result = [None] * m

    def search(used):
        choice = None
        for j in range(m):
            if result[j] is not None:
                continue
            places = [(x, mask) for x, mask in allowed[j] if not used & mask]
            if not places:
                return False
            if choice is None or len(places) < len(choice):
                index, choice = j, places
        if choice is None:
            return True
        for x, mask in choice:
            result[index] = x
            if search(used | mask):
                return True
        result[index] = None
        return False

    check(search(0))
    return result


def cyclic(positions, excluded=None):
    """All prescribed positions, odd prime order. Pair edge lengths h,p-h."""
    p = len(positions) - 1
    m = p // 2
    check(prime(p) and p > 2)
    if excluded is None:
        excluded = [()] * m
    data = []
    for h in range(1, m + 1):
        a = min(positions[h + 1], h - positions[h + 1])
        b = min(positions[p - h + 1], p - h - positions[p - h + 1])
        step = pow(h, -1, p)
        data.append((a, b, step, (h + b - a) * step % p))
    starts = seats(p, [d for a, b, step, d in data], excluded)
    paths = {}
    for j, (a, b, step, d) in enumerate(data):
        h = j + 1
        x = starts[j]
        row = [(x + (t - a) * step) % p for t in range(p + 1)]
        for arc, near in [(row[:h + 1], a), (row[h:], b)]:
            k = len(arc)
            paths[k] = arc if near == positions[k] else arc[::-1]
        check(paths[h + 1][positions[h + 1]] == x and x not in excluded[j])
        check(paths[p - h + 1][positions[p - h + 1]] == (x + d) % p)
    return finish(positions, paths)


def hamilton(n, i):
    """Rotated Walecki path, n even, 0 <= i < n/2."""
    return [(i + (t // 2 if t % 2 == 0 else -(t + 1) // 2)) % n
            for t in range(n)]


def even(n, k, r):
    """All other roots at position zero. k is order, r is zero-based."""
    check(n >= 2 and n % 2 == 0 and 1 <= k <= n and 0 <= r < k)
    m = n // 2
    positions = [0] * (n + 1)
    positions[k] = r
    paths = {}
    pairs = set(range(1, m))
    rows = iter(range(1, m))
    first = hamilton(n, 0)
    if 0 < r < k - 1:
        x = first[r]
        h = x % m
        second = hamilton(n, h)
        rows = [j for j in range(1, m) if j != h]
        if k == n:
            paths[n] = first
            cut = second.index(0)
            for arm in [second[:cut + 1], second[cut:][::-1]]:
                paths[len(arm)] = arm[::-1] if arm[0] == x else arm
        else:
            cut = k - 1
            paths[k] = first[:k]
            paths[n - cut] = first[cut:][::-1]
            paths[n] = second[::-1] if second[0] == x else second
        pairs.remove(min(cut, n - 1 - cut))
    else:
        paths[n] = first
    for h, cut in zip(rows, sorted(pairs)):
        row = hamilton(n, h)
        paths[cut + 1] = row[:cut + 1]
        paths[n - cut] = row[cut:][::-1]
    if k > 1 and r == k - 1:
        paths[k].reverse()
    return finish(positions, paths)


def even_roots(positions):
    """Search Walecki row splits directly, with no table of precomputed results."""
    n = len(positions) - 1
    check(n >= 2 and n % 2 == 0)
    m = n // 2
    full = (1 << n) - 1
    requests = []
    for left in range(m):
        right = n - 1 - left
        a = positions[left + 1]
        b = positions[right + 1]
        check(0 <= a <= left and 0 <= b <= right)
        moves = []
        for i in range(n):
            row = hamilton(n, i)
            for u in sorted({a, left - a}):
                for v in sorted({b, right - b}):
                    x, y = row[u], row[n - 1 - v]
                    if left and x == y:
                        continue
                    mask = (1 << y) | ((1 << x) if left else 0)
                    moves.append((mask, i, u, v))
        requests.append((left, moves))
    requests.sort(key=lambda q: (q[0] == 0, len(q[1])))
    paths = {}

    def place(depth, rows, labels):
        if depth == m:
            return True
        left, moves = requests[depth]
        for mask, i, u, v in moves:
            bit = 1 << (i % m)
            if rows & bit and labels & mask == mask:
                if place(depth + 1, rows ^ bit, labels ^ mask):
                    row = hamilton(n, i)
                    if left:
                        first = row[:left + 1]
                        paths[left + 1] = first if u == positions[left + 1] else first[::-1]
                    last = row[left:][::-1]
                    paths[n - left] = last if v == positions[n - left] else last[::-1]
                    return True
        return False

    if place(0, (1 << m) - 1, full):
        return finish(positions, paths)
    return None


def doubling(n, k, r):
    """Return None if both orientations fail in the fixed sum layout."""
    positions = [0] * (n + 1)
    positions[k] = r
    paths = {}
    owner = {}
    for j in range(2, n + 1):
        outer = [t // 2 if t % 2 == 0 else j - 1 - t // 2 for t in range(j)]
        arc = [j - 1 - v if j % 2 else n - j + v for v in outer[::-1]]
        paths[j] = arc
        owner[arc[0]] = j
        check(arc[-1] == 2 * arc[0] % n)
    if k == 1:
        return finish(positions, paths)
    for arm in [paths[k], paths[k][::-1]]:
        x = arm[r]
        reroute = set()
        while x and owner[x] != k and owner[x] not in reroute:
            reroute.add(owner[x])
            x = 2 * x % n
        if not x or owner[x] == k:
            paths[k] = arm
            for j in reroute:
                paths[j].reverse()
            return finish(positions, paths)
    return None


def coefficient_test(p):
    """Direct grid interpolation over every nonzero displacement tuple."""
    m = p // 2
    target = factorial(2 * m) * pow(2, -m, p) % p
    check(target)
    number = 0
    for shifts in product(range(1, p), repeat=m):
        grids = [[x for x in range(p) if x not in (j, (j + d) % p)]
                 for j, d in enumerate(shifts)]
        weights = [{x: pow(prod(x - y for y in g if y != x), -1, p)
                    for x in g} for g in grids]
        total = 0
        for xs in product(*grids):
            pairs = [(x, (x + d) % p) for x, d in zip(xs, shifts)]
            f = prod(y - x for left, right in combinations(pairs, 2)
                     for x in left for y in right)
            total += f * prod(w[x] for w, x in zip(weights, xs))
        check(total % p == target)
        number += 1
    return number


def test():
    profiles = totals = 0
    for p in (3, 5, 7):
        totals += coefficient_test(p)
        for roots in product(*(range((i + 1) // 2) for i in range(1, p + 1))):
            cyclic([None] + list(roots), [(j, j + 1) for j in range(p // 2)])
            profiles += 1
    print("coefficients", totals, "root profiles with exclusions", profiles)
    count_even = count_prime = tried = success = 0
    for n in range(1, 33):
        for k in range(1, n + 1):
            for r in range(k):
                if n % 2 == 0:
                    even(n, k, r)
                    count_even += 1
                elif prime(n):
                    pos = [0] * (n + 1)
                    pos[k] = r
                    cyclic(pos)
                    count_prime += 1
                hit = doubling(n, k, r) is not None
                tried += 1
                success += hit
                if n & (n - 1) == 0:
                    check(hit)
    print("single exceptions, even", count_even, "odd prime", count_prime)
    print("fixed layout", success, "of", tried)
    complete = seeded = 0
    for n in range(2, 9, 2):
        for roots in product(*(range((j + 1) // 2) for j in range(1, n + 1))):
            check(even_roots([None] + list(roots)) is not None)
            complete += 1
    rng = Random(20261216)
    for n in range(10, 21, 2):
        for _ in range(40):
            check(even_roots([None] + [rng.randrange(j) for j in range(1, n + 1)])
                  is not None)
            seeded += 1
    print("even lists, complete", complete, "seeded", seeded)


def main():
    if len(argv) == 1:
        test()
        return
    if argv[1] == "roots":
        positions = [None] + [int(v) for v in argv[2:]]
        if (len(positions) - 1) % 2:
            paths = cyclic(positions)
        else:
            paths = even_roots(positions)
            if paths is None:
                print("No Walecki split. Other packings were not tested.")
                return
    else:
        n, k, r = map(int, argv[1:])
        check(1 <= k <= n and 0 <= r < k)
        positions = [0] * (n + 1)
        positions[k] = r
        if n % 2 == 0:
            paths = even(n, k, r)
        elif prime(n):
            paths = cyclic(positions)
        else:
            paths = doubling(n, k, r)
            if paths is None:
                print("Fixed layout failed. The rooted instance may still pack.")
                return
    for j in sorted(paths):
        path = paths[j]
        print("P", j, "root", path[positions[j]], "path", *path)


if __name__ == "__main__":
    main()
