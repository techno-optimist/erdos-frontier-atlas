"""Verify the balanced path layouts in layout-rate.md. Python 3.9+, standard library."""
from collections import Counter
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

HAMILTON = run_path(str(Path(__file__).resolve().with_name("walecki.py")))["hamilton"]
R = 8


def check(ok):
    if not ok:
        raise ArithmeticError("layout-rate verification failed")


def parts(total, j, start):
    """Both pieces ordered from the finite outer end towards the cut."""
    row = HAMILTON(total, start)
    return row[:j], row[j-1:][::-1]


def layout(m, extra):
    b = isqrt(m)
    b -= 1 - b % 2
    c, t = divmod(m, b)
    check(11 <= b <= c <= b+4 and b % 2 == 1)
    for sign in (-1, 1):
        d = gcd(8*c + sign, 4 + sign*b)
        check(1 <= d <= 63 and (8*(c-b) - 31*sign) % d == 0)
    total, n = 2*m, 2*m+extra
    compressed = 2*b*c

    def embed(z):
        z %= compressed
        return z + t*(z >= b*c)

    check(all(embed(z+b*c) == (embed(z)+m) % total for z in range(compressed)))
    active = {embed(z) for z in range(compressed) if z % c >= R}
    check(len(active) == 2*b*(c-R))

    used, fixed, sizes = set(), set(), set()
    edges, mirrored = bytearray(n*n), bytearray(n*n)
    columns = [0]*total
    min_degree = total
    max_loss = 0

    def inspect(j, start):
        check(start % m not in used)
        used.add(start % m)
        pieces = parts(total, j, start)
        for piece in pieces:
            check(len(set(piece)) == len(piece))
            sizes.add(len(piece))
            path = [total]+piece if extra else piece
            for x, y in zip(path, path[1:]):
                key = min(x, y)*n + max(x, y)
                check(x != y and not edges[key])
                edges[key] = 1
        return pieces

    for j in range(1, t+1):
        for piece in inspect(j, b*c+j-1):
            fixed.add(piece[0])
    for r in range(c):
        low = t + r*b + 1
        least = (low, total+1 - (low+b-1))
        count = [[0]*total for _ in range(2)]
        for u in range(b):
            j, s = low+u, 2*c*u+r
            for side, piece in enumerate(inspect(j, embed(s))):
                y = s + side*b*c
                check(piece[0] == embed(y))
                if r < R:
                    fixed.add(piece[0])
                    continue
                k = (least[side]-4*t)//(2*c)
                check(k >= 1)
                interval = {embed(y+a) for a in range(-c*k, c*k)}
                check(interval.issubset(piece))
                allowed = active & interval
                check(len(allowed) == 2*k*(c-R))
                min_degree = min(min_degree, len(allowed))
                max_loss = max(max_loss, len(piece)-len(allowed))
                for x in allowed:
                    count[side][x] += 1

                # Inspect every finite reflected pair, including those outside the support.
                a = len(piece)-extra
                for j0 in range(a//2):
                    x, w = piece[j0], piece[a-1-j0]
                    if a % 2 == 0:
                        check(min(abs(x-w), total-abs(x-w)) == a//2)
                    else:
                        check(any((2*(x+w)-4*embed(s)-sign*a+1) % total == 0
                                  for sign in (-1, 1)))
                    key = min(x, w)*n + max(x, w)
                    mirrored[key] += 1
        if r >= R:
            for side in range(2):
                k = (least[side]-4*t)//(2*c)
                for v in range(total):
                    check(count[side][v] == (k if v in active else 0))
                    # One unit here represents normalized weight 1/(2*(c-R)).
                    columns[v] += count[side][v]//k
    check(used == set(range(m)) and sizes == set(range(1, total+1)))
    check(sum(edges) == n*(n-1)//2)
    check(fixed == set(range(total))-active)
    check(all(value == (2*(c-R) if v in active else 0)
              for v, value in enumerate(columns)))
    return max(mirrored), min_degree, max_loss


def small(m, extra, restrict):
    """Enumerate the restricted assignments and their fibers in both parities."""
    n = 2*m
    rows = []
    for j in range(1, m+1):
        rows.extend(parts(n, j, j-1))
    rows.sort(key=len)
    choices = []
    for piece in rows:
        allowed = {x for j, x in enumerate(piece)
                   if not restrict or not j or (x + 3*j + len(piece)) % 5}
        row = []
        for j, x in enumerate(piece):
            if x not in allowed:
                continue
            orbit = min(j+extra, len(piece)-1-j)
            t = len(piece)-1-extra-j
            y = piece[t] if t >= 0 else None
            row.append((x, orbit, y if y in allowed and x != y else None))
        choices.append(row)
    profile, arrows = [0]*n, [None]*n
    counts, predicted = Counter(), {}

    def visit(i, taken):
        if i < n:
            for x, orbit, y in choices[i]:
                if not taken >> x & 1:
                    profile[i], arrows[x] = orbit, y
                    visit(i+1, taken | (1 << x))
            return
        seen = set()
        cycles = 0
        for v in range(n):
            trail = set()
            while v is not None and v not in seen:
                trail.add(v)
                seen.add(v)
                v = arrows[v]
            cycles += v in trail
        key = tuple(profile)
        counts[key] += 1
        check(predicted.setdefault(key, 1 << cycles) == 1 << cycles)

    visit(0, 0)
    check(counts and counts == predicted)
    return sum(counts.values()), len(counts)


def main():
    weights = profiles = 0
    for m in range(1, 6):
        for extra in (0, 1):
            for restrict in (False, True):
                w, h = small(m, extra, restrict)
                weights += w
                profiles += h
    print("small assignments and profile counts", weights, profiles)
    peak = 0
    tested = 0
    for m in (121, 122, 131, 132, 143, 144, 154, 164, 168, 169, 173, 255, 400):
        for extra in (0, 1):
            d, minimum, loss = layout(m, extra)
            peak = max(peak, d)
            tested += 1
            check(minimum > 0 and loss >= 0)
    print("balanced layouts", tested, "largest order", 801)
    print("maximum measured number of parallel reflections", peak)


if __name__ == "__main__":
    main()
