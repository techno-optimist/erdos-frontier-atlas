"""Keep the complementary half fixed and use donors of the spanning parity."""
from collections import Counter
from math import prod
from pathlib import Path
import runpy


cycle = runpy.run_path(str(Path(__file__).with_name("several.py")))
partitions, require, peel, shape, half, image, options, partners = (
    cycle[name] for name in ("partitions", "require", "peel", "shape", "half",
                             "image", "options", "partners"))


def parameters(n, sizes):
    b, *small = [u-1 for u in sizes if u > 1]
    e, r = sizes.count(1), len(sizes)-1
    fixed, gains = [], []
    slack = e
    for p in reversed(small):
        if not gains and p-1 <= slack:
            fixed.append(p)
            slack -= p-1
        else:
            gains.append(p)
    if not gains:
        return r, fixed, ()
    w = len(gains)
    if len(gains) > 1 and sum(fixed)+gains[0] <= r:
        first = gains.pop(0)
        w = max(0, len(gains)+1-first)
        fixed.insert(0, first)
    loads = (1,)*w + tuple(fixed)
    gains = tuple(v-(i < w) for i, v in enumerate(reversed(gains)))
    require(sum(loads) <= r and n-r-sum(loads)-sum(gains) == b, "wrong total")
    require(n-2*r-sum(gains) >= b-slack >= 2 and min(gains) > 0, "wrong gaps")
    return r, loads, gains


def base(n, sizes, r, loads, gains):
    b = sizes[0]-1
    parts = tuple(loads)+(b+sum(gains), r)
    initial, rest = peel(n+2, parts)
    cut = n-r
    center = cut + (2*cut > n)
    shape(initial, n+2, center, r+1, list(loads)+[b+sum(gains)])
    if not gains:
        return ()

    f = list(range(n+2))
    last = total = 0
    for p in parts:
        total += p
        v = total + (2*total > n)
        f[last] = v
        last = v
    physical = [f.index(v) for v in range(1, n+1)]
    require(image(half(n), physical) == rest, "wrong smaller host")
    require(physical[cut] == sum(loads) and center == cut+1, "wrong branch")
    require(set(physical[:r]) | {physical[cut]} == set(range(r+1)), "wrong hubs")
    require(physical[r:cut] == list(range(r+1, cut+1)), "wrong leaf interval")
    return physical


def check(n, sizes, r, gains, physical, trial):
    gaps = tuple(sum(gains[i:]) for i in range(len(gains)))
    match = partners(n, r, gaps)
    x, m = n-r, len(gaps)
    remaining = set(half(n+2))
    positions = list(range(n))
    # Apply the leaf exchanges directly in physical labels.
    for i, which in enumerate(trial):
        donor, lower = options(n, r, gaps, i+1)[which]
        change = physical.copy()
        if i < len(match):
            v = match[i]
            change[x], change[v] = change[v], change[x]
        for e in image(donor, [change[p] for p in positions]):
            remaining.remove(e)
        positions = [positions[j] for j in lower]
    change = physical.copy()
    change[x], change[0] = physical[m-1], physical[x]
    for i in range(1, m):
        change[i] = physical[i-1]
    for e in image(half(n-2*m), [change[p] for p in positions]):
        remaining.remove(e)
    shape(remaining, n+2, x+1, r+1, [v-1 for v in sizes if v > 1])


def replay(n):
    counts, examples = Counter(), []
    tests = pairs = 0
    for sizes in partitions(n+1):
        if len(sizes) < 2 or sizes[1] < 2:
            continue
        r, loads, gains = parameters(n, sizes)
        physical = base(n, sizes, r, loads, gains)
        m = len(gains)
        counts[m] += 1
        if not gains:
            continue
        for trial_number, trial in enumerate(cycle["trials"](n, r, gains)):
            if trial_number:
                check(n, sizes, r, gains, physical, trial)
                tests += 1
            else:
                if m == 1:
                    pairs += trial[0]
                if sizes[-1] > 1:
                    code = "".join(format(v-1, "X") for v in sizes)
                    examples.append((code, trial))
    total = sum(counts.values())
    require(total == len(partitions(n+1))-n-1 and max(counts) <= 4, "wrong totals")
    print(n+2, total, *(counts[i] for i in range(5)), tests)
    if n == 17:
        print("Pairs with one donor", pairs)
        for code, trial in examples:
            print(code, *trial, "=", prod(trial))


if __name__ == "__main__":
    print("order total strict m1 m2 m3 m4 checks")
    for size in range(3, 18):
        replay(size)
