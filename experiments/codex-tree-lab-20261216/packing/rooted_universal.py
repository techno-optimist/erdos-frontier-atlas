"""Independent arithmetic checks for §§4-6 of path-offsets.md. Python 3.9+."""

from itertools import combinations_with_replacement
from math import gcd


def check(ok):
    if not ok:
        raise ArithmeticError("offset control failed")


def norm(m, z):
    n = 2 * m + 1
    return min(z % n, -z % n)


def c(m, t):
    return (m + t) // 2 if (m + t) % 2 == 0 else (m - t - 1) // 2


def high(m, k, t):
    return (k // 2 + (-1 if k % 2 else 1) * c(m, t)) % m


def low(m, k, t):
    check(0 <= t < k)
    return (k + t) // 2 if (k + t) % 2 == 0 else (k - t - 1) // 2


def valid(m, k, t, x):
    """Test the two actual endpoints, with both choices of relative sign."""
    first, second = 2 * x + 1, 2 * ((x - k) % m) + 1
    d = min(2 * t + 1, m)
    return d in (norm(m, first - second), norm(m, first + second))


def local(m):
    """Every high, low and spoke position. Also check the growth condition."""
    count = 0
    r = m // 2
    for t in range(r + 1):
        check(norm(m, 2 * t + 1) == min(2 * t + 1, m))
    for k in range((m + 1) // 2):
        for t in range(r + 1):
            x = high(m, k, t)
            check(k <= x < m and valid(m, k, t, x))
            if t < k:
                y = low(m, k, t)
                check(0 <= y < k and valid(m, k, t, y))
                if m % 2:
                    check(gcd(m, x - y) == gcd(m, 2 * t + 1) < 2 * k)
                else:
                    check((x - y) % m == r)
            if t == k and k:
                check(all(valid(m, k, t, y) for y in range(k)))
                if m % 2:
                    check(gcd(m, 1 if k > 1 else x) < 2 * k)
                else:
                    check(x == r + k)
            count += 1
    return count


def even(m):
    """All hypothetical S for the narrow interval argument, by exact residue sets."""
    r, L = m // 2, m // 4
    universe = set(range(m))
    full = set()
    for a in range(r):
        targets = [set(), set()]
        calibrated = set()
        for k in range(r):
            # H = sign * (z or w) - floor(k/2), before the optional k.
            sign = -1 if k % 2 else 1
            changes = {0}
            if k > a:
                changes.add(low(m, k, a) - high(m, k, a))
            for endpoint in (0, k):
                for delta in changes:
                    targets[k % 2].add((sign * (k // 2 - endpoint - delta)) % m)
                if k == a:
                    for y in range(k):
                        delta = y - high(m, k, a)
                        calibrated.add((sign * (k // 2 - endpoint - delta)) % m)
        # With distance m special, z=w. For a=r-1 the sum S is restricted.
        if a < r - 1:
            check(calibrated | targets[0] | targets[1] == universe)
        else:
            for copies in range(1, m):
                S = (copies * c(m, r) + (m - copies) * c(m, r - 1)) % m
                check(S in (0, r))
                if S:
                    k = r - 1
                    total = ((copies - 1) * high(m, k, r)
                             + (m - copies) * high(m, k, r - 1) + r)
                    check(total % m == 0 or (total + k) % m == 0)
        if 2 * a >= r:
            # A maximum at k=a gives an interval and a smaller regular
            # request adds the shift r.
            check({(x + shift) % m for x in range(2 * a) for shift in (0, r)}
                  == universe)
            continue

        # Missing-residue table in Section 6, for all choices of the special t.
        u, v = a // 2, (a + 1) // 2
        Z = set(range(r - u, r + u + 1))
        W = set(range(r + 1 - v, r + v + 1))
        if r % 2:
            W.update((L + 1, 3 * L + 2))
        else:
            Z.update((L, 3 * L))
        check(universe - targets[0] == Z and universe - targets[1] == W)
        seen = {}
        for t in range(a, (r + 1) // 2):
            for z in Z:
                w = (z - 2 * t) % m
                if w not in W:
                    continue
                check((w == L + 1) if r % 2 else (z == 3 * L))
                S = (z - t + c(m, t)) % m
                check(seen.setdefault(S, t) == t)
                full.add((a, S))
    check({(copies * (r + 1) + end) % m
           for copies in range(m) for end in (0, 1)} == universe)
    return len(full)


def direct(m):
    """No formulas for offsets: enumerate positions and form modular sumsets."""
    r = m // 2
    options = [[{x for x in range(m) if valid(m, k, t, x)}
                for t in range(r + 1)] for k in range((m + 1) // 2)]
    count = 0
    for ts in combinations_with_replacement(range(r + 1), m):
        possible = False
        for k, row in enumerate(options):
            sums = {0}
            one_spoke = set()
            for t in ts:
                one_spoke = ({(x + y) % m for x in one_spoke for y in row[t]}
                             | {(x + t + end) % m for x in sums for end in (0, k)})
                sums = {(x + y) % m for x in sums for y in row[t]}
            if 0 in one_spoke or (not k and 0 in sums):
                possible = True
                break
        check(possible)
        count += 1
    return count


def main():
    print("position controls", sum(local(m) for m in range(3, 129)))
    print("narrow residuals", sum(even(m) for m in range(4, 129, 2)))
    print("distance multisets by direct enumeration", sum(direct(m) for m in range(3, 12)))


if __name__ == "__main__":
    main()
