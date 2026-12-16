"""Independent certificate via scaled counts and exact polynomial products.

Python 3.9+, standard library only. No dependence on the C++ calculations.
"""
import argparse
from decimal import Decimal, localcontext, Inexact, Rounded
import json
from pathlib import Path


A, B = 79322905705, 1000000000
BITS = 124
BLOCKS = [
    (53583, 53599), (107153, 107197), (214327, 214409),
    (428640, 428787), (857349, 857596), (1714677, 1715089),
    (3429541, 3430210), (6859047, 6860131), (13718578, 13720317),
    (27437092, 27439871), (54875420, 54879841),
    (109750715, 109757733), (219504545, 219515656),
    (439008832, 439026399),
]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def power(poly, d):
    """Kronecker substitution with a decimal radix larger than the mass."""
    offset, row = poly
    if d == 1:
        return poly
    step = len(str(sum(row) ** d))
    length = (d * (len(row) - 1) + 1) * step
    # Decimal is used as a fast *integer*. The product, including each
    # intermediate square, fits without rounding in the chosen precision.
    with localcontext() as ctx:
        ctx.prec = length
        ctx.Emax = max(ctx.Emax, length)
        ctx.traps[Inexact] = ctx.traps[Rounded] = True
        x = Decimal("".join(str(n).zfill(step) for n in row))
        y = x * x if d == 2 else x * x * x
        packed = format(y, "f").zfill(length)
    require(len(packed) == length and packed.isdigit(), "invalid packing")
    out = [int(packed[i:i+step]) for i in range(0, length, step)]
    require(sum(out) == sum(row) ** d, "convolution mass")
    return d * offset, out


def add(x, y):
    i, a = x
    j, b = y
    start = min(i, j)
    row = [0] * (max(i + len(a), j + len(b)) - start)
    row[i-start:i-start+len(a)] = a
    for k, v in enumerate(b):
        row[j-start+k] += v
    return start, row


def lower(poly, factor, shift, bits):
    i, row = poly
    values = [(v * factor) >> bits for v in row]
    while values and not values[-1]:
        values.pop()
    require(values, "row lost to rounding")
    start = 0
    while not values[start]:
        start += 1
    return i + shift + start, values[start:]


def lift(state, d):
    """Attach one new root to d identical branches."""
    vacant, occupied, m, n, a0, alpha = state
    x, y = B * n ** d, A * m ** d
    bits = max(0, (x + y).bit_length() - BITS)

    def upper(v):
        return (v + (1 << bits) - 1) >> bits

    free = lower(power(add(vacant, occupied), d), B, 0, bits)
    taken = lower(power(vacant, d), A, 1, bits)
    return free, taken, upper(x), upper(x+y), d * alpha, max(d * alpha, 1 + d * a0)


def verify(state, h, lo, hi):
    free, taken, _, bound, _, alpha = state
    offset, c = add(free, taken)
    lost = bound - sum(c)
    require(lost >= 0 and alpha == 14 * 2 ** h - 1, "mass or degree")
    require(offset <= lo - 2 <= hi < offset + len(c) - 2, "block not enclosed")
    for k in range(lo-1, hi+2):
        j = k - offset
        l, m, r = c[j-1:j+2]
        if lo <= k <= hi:
            require(l * r > (m + lost) ** 2, f"break at {k}")
        else:
            require((l + lost) * (r + lost) < m ** 2, f"neighbor at {k}")
        require(80 * B * m > A * (l + lost) and 78 * B * (m + lost) < A * l,
                f"ratio bounds at {k}")
    return offset, c, lost


def controls():
    require(power((3, [2, 7, 1]), 3) == (9, [8, 84, 306, 427, 153, 21, 1]),
            "cubic test")
    require(power((1, [9, 0, 2]), 2) == (2, [81, 0, 36, 0, 4]), "square test")
    seed = ((0, [B]), (1, [A]), B, B+A, 0, 1)
    require(lift(seed, 1)[:2] == ((0, [B*B, A*B]), (1, [A*B])), "edge test")
    return seed


def profile(state, h, lo, hi, offset, c, lost):
    """Rounded samples for a figure. All sign checks precede this function."""
    span = hi - lo + 1
    start, end = lo - 2 * span, hi + 2 * span
    require(offset < start < end < offset + len(c)-1, "profile window")
    grid = {start + (end-start) * j // 144 for j in range(145)}
    grid.update((lo-1, lo, hi, hi+1, (lo+hi)//2))
    data = []
    for k in sorted(grid):
        j = k - offset
        l, m, r = c[j-1:j+2]
        require(min(l, m, r) > 0, "empty sample")
        # Enclose the relative change of consecutive coefficient ratios.
        low = (l*r - (m+lost)**2) / (m+lost)**2
        high = ((l+lost)*(r+lost) - m*m) / (m*m)
        require(high - low < 1e-14, "sample too imprecise")
        if lo <= k <= hi:
            require(l*r > (m+lost)**2, "sampled break")
        else:
            require((l+lost)*(r+lost) < m*m, "sampled strict rank")
        values = []
        for i, row in state[:2]:
            mass = row[k-i] if 0 <= k-i < len(row) else 0
            values.append(mass/state[3])
        data.append([k, *[float(f"{v:.10g}") for v in
                          (low, A*l/(B*m), *values)]])
    return dict(h=h, first=lo, last=hi, points=data)


def run(stop, samples, check):
    chart = []
    branch = controls()
    for _ in range(7):
        branch = lift(branch, 1)
    for h in range(1, stop+1):
        branch = lift(branch, 2)
        if h < 12:
            continue
        state = lift(branch, 3)
        lo, hi = BLOCKS[h-12]
        offset, c, lost = verify(state, h, lo, hi)
        if h == 12:
            for wrong in [(lo-1, hi), (lo+1, hi), (lo, hi-1), (lo, hi+1)]:
                try:
                    verify(state, h, *wrong)
                except ValueError:
                    continue
                raise ValueError("damaged interval passed")
        if samples or check:
            row = profile(state, h, lo, hi, offset, c, lost)
            if samples:
                print(json.dumps(row, separators=(",", ":")), flush=True)
            else:
                chart.append(row)
        else:
            print("PASS", h, lo, hi, hi-lo+1, "ratio in (1/80,1/78)", flush=True)
    if check:
        document = Path(__file__).with_name("fall.html").read_text(encoding="utf-8")
        start = '<script type="application/json" id="results">'
        require(document.count(start) == 1, "missing sample set")
        stored = json.loads(document.split(start)[1].split('</script>')[0])
        require(chart == stored, "stale figure")
        print("PASS all fourteen height profiles and embedded samples")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("height", type=int, choices=range(12,26), nargs="?")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--samples", action="store_true")
    mode.add_argument("--check-page", action="store_true")
    opts = parser.parse_args()
    if opts.check_page and opts.height not in (None, 25):
        parser.error("--check-page requires all heights")
    run(opts.height or (25 if opts.check_page else 17), opts.samples, opts.check_page)
