"""Finite checks of the exact whole-branch threshold. Keep ternary.py beside it."""

from pathlib import Path
from runpy import run_path


tables = run_path(str(Path(__file__).with_name("ternary.py")))
sumset = tables["sumset"]
counts = tables["counts"]
root = tables["add_root"]


def join(left, right):
    """Add a branch right at the root of left, allowing one deletion."""
    out = {}
    for (a, i), x in left.items():
        for (b, j), y in right.items():
            if a == b != 2 or i + j > 1:
                continue
            out[a, i+j] = out.get((a, i+j), 0) | sumset(x, y)
    return tuple(sorted(out.items()))


def small_gaps():
    # Every rooted tree with at least two vertices can be split at a root
    # edge. Identical tables may be merged because join uses nothing else.
    states = [[], [root([], 1)]]
    for n in range(2, 17):
        here = set()
        for i in range(1, n):
            for left in states[i]:
                for right in states[n-i]:
                    here.add(join(left, right))
        states.append([dict(t) for t in here])
        missing = 0
        for table in states[-1]:
            initial = counts(table, 0)
            lo = (initial & -initial).bit_length() - 1
            hi = initial.bit_length() - 1
            interval = ((1 << (hi-lo+1)) - 1) << lo
            missing |= interval & ~counts(table, 1)
        values = [i for i in range(n+1) if missing >> i & 1]
        if values != {13: [6], 15: [7], 16: [7, 8]}.get(n, []):
            raise ValueError(("missing counts", n, values))
        if n >= 13:
            print("order", n, "tables", len(here), "gaps", values)


def threshold(h, d):
    return ((3 + 2*d)*3**(h-1) - 1)//2


def lower():
    # Compute each core by repeated root additions, then attach a path
    # above its root one vertex at a time. Test padded examples through 200.
    tested = set()
    for d in range(3, 10):
        tree = root([], 6)
        for h in range(1, 8 if d <= 4 else 7):
            tree = root([tree] * (d if h == 1 else 3), 6)
            n = threshold(h, d)
            for (_, k), mask in tree.items():
                if k >= h:
                    continue
                for i in range(n-k+1):
                    if (mask >> i) & 1 and abs(2*i-n+k) < d-1+(h-1-k):
                        raise ValueError(("discrepancy", h, d, k, i))
            # At budget h-1 check every integer in the claimed gap of
            # length d-2, and check that the two neighbors are attained.
            k = h-1
            left = (n-k-(d-3))//2
            right = left + d-3
            blocked = ((1 << (right-left+1)) - 1) << left
            possible = counts(tree, k)
            neighbors = (1 << (left-1)) | (1 << (right+1))
            if possible & blocked or (possible & neighbors) != neighbors:
                raise ValueError(("gap", h, d))
            if d > 4:
                continue
            padded = tree
            for t in range(n, 201, 2):
                a = (t-h+1)//2
                if (counts(padded, h-1) >> a) & 1:
                    raise ValueError(("padding", h, d, t, a))
                tested.add((h, t))
                padded = root([root([padded], 6)], 6)
    for t in range(4, 201):
        h = tables["budget"](t)
        if t < threshold(h, 4) and (t - threshold(h, 3)) % 2:
            h -= 1
        if (h, t) not in tested:
            raise ValueError(("missing threshold witness", t, h))
    print("gap lengths 1 through 7, discrepancy and all lower examples through 200 passed")


if __name__ == "__main__":
    small_gaps()
    lower()
