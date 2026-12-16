"""Exact finite counts for rooted-pair-rate.md. Run python3 -IB rooted_pair_rate.py."""
from collections import Counter
from itertools import product
from pathlib import Path
import runpy


def check(ok):
    if not ok:
        raise ArithmeticError("endpoint profile check failed")


def factor(m):
    return next(p for p in range(2, m+1) if m % p == 0)


def options(m, h):
    """One row per pair profile, from the two displacement formulas."""
    for v in range(m-h):
        # Left endpoint anchor. The right root's even distance is 2v.
        yield ((v, 1 if 2*v == m else 0), (v+h, 2 if 2*(v+h) == m else 0))
    for d in range(1, h+1):
        # Right endpoint anchor. The left root has shorter distance d.
        row = []
        for j in sorted({d, 2*h-d}):
            z = j//2 if j % 2 == 0 else m-(j+1)//2
            bit = 0
            if m % 2 == 0:
                bit = 1 if j == m else 2 if j == m-1 else 0
            row.append((z, bit))
        yield tuple(row)


def rotate(m, mask, k):
    return ((mask << k) | (mask >> (m-k))) & ((1 << m)-1)


def counts(m):
    """Count all prefixes by their reachable sums at each set of mirror flags."""
    states = {(1, 0, 0, 0): 1}
    p = factor(m)
    lower = 1
    for h in range(1, m):
        rows = list(options(m, h))
        check(len(rows) == m)
        num = sum((row[-1][0] - row[0][0]) % p == 0 for row in rows)
        check(num == (h+p-1)//p + (m-h if h % p == 0 else 0))
        lower *= num
        nxt = Counter()
        for cur, count in states.items():
            for row in rows:
                view = [0]*4
                for z, bit in row:
                    for used, mask in enumerate(cur):
                        if mask and not used & bit:
                            view[used | bit] |= rotate(m, mask, z)
                a, b, c, d = view
                # With equal sum, an entry using fewer flags dominates its supersets.
                nxt[a, b & ~a, c & ~a, d & ~(a|b|c)] += count
        states = nxt
        check(sum(states.values()) == m**h)
    missing = incomplete = 0
    for (a, b, c, d), count in states.items():
        # Residue zero also works by the separate spanning-anchor case.
        gap = m - bin(a|b|c|d|1).count("1")
        if gap:
            incomplete += count
            missing += count*gap
    check(lower*(m - m//p - 1) <= missing <= m*incomplete)
    return incomplete, missing


def compare(m, constructor):
    """Compare with the document's ordinary set-valued displacement program."""
    choices = []
    for h in range(1, m):
        profiles = [(0, v) for v in range(m-h)] + [(d, 0) for d in range(1, h+1)]
        choices.append([constructor["offers"](m, 1, h, a, b) for a, b in profiles])
    incomplete = missing = 0
    for rows in product(*choices):
        live = constructor["choices"](m, 1, rows)[-1]
        gap = m - len({z for z, mask in live} | {0})
        if gap:
            incomplete += 1
            missing += gap
    return incomplete, missing


def growth():
    checked = 0
    for m in range(2, 9):
        for x in range(1, 1 << m):
            for y in range(1, 1 << m):
                total = 0
                for i in range(m):
                    if y >> i & 1:
                        total |= rotate(m, x, i)
                if any(rotate(m, total, j) == total for j in range(1, m)):
                    continue
                check(2*(bin(total).count("1") - bin(x).count("1")) >= bin(y).count("1")
                      or not y & (y-1))
                checked += 1
    return checked


def main():
    constructor = runpy.run_path(str(Path(__file__).resolve().with_name("rooted_pairs.py")))
    print("m   profiles missing some spanning choice   missing complete lists")
    for m in [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 15]:
        result = counts(m)
        if m <= 6:
            check(result == compare(m, constructor))
        print(m, *result, flush=True)
    print("aperiodic sum checks through group order eight", growth())


if __name__ == "__main__":
    main()
