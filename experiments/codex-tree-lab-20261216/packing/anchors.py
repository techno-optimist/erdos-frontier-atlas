"""Two ways to add a vertex to an odd-order host. See anchors.md."""

from itertools import permutations, product
from math import factorial, prod
from pathlib import Path
from random import Random
import runpy

PATHS = runpy.run_path(str(Path(__file__).with_name("walecki.py")))


def check(ok):
    if not ok:
        raise ArithmeticError("anchored path construction failed")


def assign(deltas):
    """Hall insertion, as in path-offsets.md. The first row is unrestricted."""
    h = len(deltas) + 1
    starts = [-1] * h
    occupied = [-1] * h
    for j, d in enumerate(deltas, 1):
        free = sorted(set(range(h)) - set(starts[1:j]))
        u, v = free[:2]
        const = (u + v + d) % h
        current = j
        for _ in range(h):
            target = (const - v) % h
            check((target - u) % h == deltas[current - 1])
            starts[current] = u
            other = occupied[target]
            occupied[target] = current
            if other == -1:
                break
            u, v, current = v, starts[other], other
        else:
            raise ArithmeticError("no free target")
    starts[0], = set(range(h)) - set(starts[1:])
    check(len({(i + d) % h for i, d in zip(starts[1:], deltas)}) == h - 1)
    return starts


def offsets(spec):
    """spec gives (a,b) in increasing short edge length, beginning at 2."""
    h = len(spec)
    p = 2 * h + 1
    check(h >= 2)
    for length, (a, b) in enumerate(spec, 2):
        if length == 2:
            check(1 <= a <= 2 and 1 <= b <= p)
            yield a - 1, b
        else:
            check(2 <= a <= length and 0 <= b <= p + 2 - length)
            check(a - 2 != b)
            yield a - 2, -b


def vertical(spec):
    """Return cycles as lists of vertices in order, starting at V(0)."""
    h = len(spec)
    p = 2 * h + 1
    pairs = list(offsets(spec))
    distances = {min((u - v) % p, (v - u) % p) for u, v in pairs}
    check(len(distances) == 1 and 0 not in distances)
    times = [(-(u + v) * pow(2, -1, p)) % p for u, v in pairs]
    check((2 * times[0] + 1) % p != 0 and all(times[1:]))
    path = PATHS["hamilton"](2 * h, 0)
    starts = assign([path[t - 1] % h for t in times[1:]])
    cycles = []
    for i, t in zip(starts, times):
        base = [2 * h] + [(u + i) % (2 * h) for u in path]
        row = base[t:] + base[:t]
        if cycles and row[0] in cycles[0][:2]:
            row = [(v + h) % (2 * h) if v < 2 * h else v for v in row]
        cycles.append(row)
    return cycles


def seating(data, p):
    """Try the slots and signs from the polynomial proof, finite search."""
    h = len(data)
    slots = [None] * h

    def place(j, free, occupied):
        if j == h:
            return True
        c, s = data[j]
        for x in free:
            choices = [(x + c, s)]
            if j:
                choices.append((x + 1 - c, -s))
            for v, step in choices:
                used = {v % p} if j else {v % p, (v + step) % p}
                if not occupied & used:
                    slots[j] = (v, step)
                    if place(j + 1, [t for t in free if t != x], occupied | used):
                        return True
        return False

    check(place(0, list(range(0, 2 * h, 2)), set()))
    return slots


def spread(spec):
    """Distinct cyclic separations, p prime."""
    h = len(spec)
    p = 2 * h + 1
    check(PATHS["prime"](p))
    pairs = list(offsets(spec))
    check({min((v-u) % p, (u-v) % p) for u, v in pairs} == set(range(1, h + 1)))
    data = []
    for u, v in pairs:
        step = pow(v - u, -1, p)
        data.append((-u * step % p, step))
    return [[(first + j * step) % p for j in range(p)]
            for first, step in seating(data, p)]


def construct(spec, method=vertical):
    """Return the root offsets and the verified labeled paths."""
    h = len(spec)
    p = 2 * h + 1
    cycles = method(spec)
    used = {row[0] for row in cycles} | {cycles[0][1]}
    check(len(used) == h + 1)
    free = set(range(p)) - used
    pos = [None] * (p + 2)
    paths = {}
    for length in range(h + 1, 1, -1):
        long = p + 2 - length
        row = cycles[length - 2]
        pos[length + 1], pos[long + 1] = spec[length - 2]
        if length == 2:
            paths[3] = [p, row[0], row[1]]
            paths[p + 1] = [p] + row[1:] + [row[0]]
        else:
            arc = row[:length - 1]
            leaf = min(free - set(arc))
            free.remove(leaf)
            paths[length + 1] = [leaf, p] + arc
            paths[long + 1] = [row[0]] + row[-1:-long-1:-1]
    last, = free
    paths[2] = [p, last]
    pos[1] = pos[2] = 0
    return pos, PATHS["finish"](pos, paths)


def central(h):
    return [(1, h)] + [((j + 1) // 2, (2*h + 4 - j) // 2) for j in range(3, h+2)]


def family(h, e, near, method):
    data = [(1 + e, h + e)]
    for j, u in enumerate(near, 3):
        target = h + (h % 2 == 0) if method == vertical else j - 2
        data.append((u + 2, target - u))
    return data


def coefficient(h):
    """Verify the bivariate-list coefficient by interpolation on the grids."""
    p = 2 * h + 1
    seats = list(range(0, 2 * h, 2))
    # Distinct special anchors, arbitrary ordinary offsets c != 1-c.
    special = (2, 3)
    choices = [(j, 1-j) for j in range(1, h)]
    weight = prod(x-y for x in seats for y in seats if x != y)
    total = 0
    for xs in permutations(seats):  # V(x) kills all other terms
        vand = prod(x-y for i, x in enumerate(xs) for y in xs[:i])
        for ys in product(*choices):
            den = weight * prod(2*y-1 for y in ys)
            first, second = (xs[0] + z for z in special)
            anchors = [first] + [x + y for x, y in zip(xs[1:], ys)]
            f = vand * prod(x-y for i, x in enumerate(anchors) for y in anchors[:i])
            f *= prod(x-second for x in anchors[1:])
            total += f * pow(den, -1, p)
    check(total % p == ((-1)**(h*(h-1)//2) * factorial(h)**2) % p != 0)


def main():
    for h in range(2, 51):
        pos, _ = construct(central(h))
        check(all(abs(2*pos[j] - j + 1) <= 1 for j in range(1, len(pos))))
    print("central lists", 49)
    complete = 0
    for h in range(2, 8):
        seen = set()
        for e in (0, 1):
            for roots in product(*(range(j-1) for j in range(3, h+2))):
                pos, _ = construct(family(h, e, roots, vertical))
                seen.add(tuple(min(r, j-1-r) for j, r in enumerate(pos) if j))
                complete += 1
        check(len(seen) == 2 * factorial(h))
    print("common separation lists", complete)

    direct = 0
    for h in (2, 3, 5, 6):
        coefficient(h)
        for e in (0, 1):
            for roots in product(*([v for v in range(j-1) if 2*v != j-2]
                                   for j in range(3, h+2))):
                construct(family(h, e, roots, spread), spread)
                direct += 1
    print("distinct separation lists", direct, "coefficient checks", 4)

    rng = Random(20261216)
    extra = 0
    for h in range(2, 27):
        for method in (vertical, spread):
            if method == spread and not PATHS["prime"](2*h+1):
                continue
            for _ in range(4):
                roots = [rng.choice([v for v in range(j-1)
                                     if method == vertical or 2*v != j-2])
                         for j in range(3, h+2)]
                construct(family(h, rng.randrange(2), roots, method), method)
                extra += 1
    print("additional lists", extra)


if __name__ == "__main__":
    main()
