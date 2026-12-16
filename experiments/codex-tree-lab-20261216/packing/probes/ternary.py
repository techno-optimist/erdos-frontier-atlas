"""Independent finite checks of the bipartition bounds in ternary.md."""


def budget(n):
    k, threshold = 0, 4
    while threshold <= n:
        k += 1
        threshold = 3 * threshold + 1
    return k


def sumset(left, right):
    out = 0
    while left:
        bit = left & -left
        left -= bit
        out |= right << (bit.bit_length() - 1)
    return out


def add_root(children, limit):
    """(root color, deletion count) -> bit set of all possible A counts."""
    # 0 and 1 are B and A. Color 2 deletes the vertex.
    out = {(0, 0): 1, (1, 0): 2}
    if limit:
        out[2, 1] = 1
    for child in children:
        joined = {}
        for (c, i), left in out.items():
            for (d, j), right in child.items():
                if c == d != 2 or i + j > limit:
                    continue
                key = c, i + j
                joined[key] = joined.get(key, 0) | sumset(left, right)
        out = joined
    return out


def counts(table, limit):
    result = 0
    for (_, used), mask in table.items():
        if used <= limit:
            result |= mask
    return result


def check(table, n):
    initial = counts(table, 0)
    lo = (initial & -initial).bit_length() - 1
    hi = initial.bit_length() - 1
    wanted = ((1 << (hi - lo + 1)) - 1) << lo
    if wanted & ~counts(table, budget(n)):
        raise ArithmeticError(("missing size", n, table))


def all_shapes():
    # IDs in order of increasing size. Child IDs form an unordered multiset.
    library = []

    def forests(size, start=0):
        if size == 0:
            yield ()
            return
        for i in range(start, len(library)):
            n, child = library[i]
            if n > size:
                break
            for tail in forests(size - n, i):
                yield (child,) + tail

    tested = 0
    for n in range(1, 14):
        batch = []
        for children in forests(n - 1):
            table = add_root(children, 2)
            check(table, n)
            tested += 1
            # Only smaller trees are needed as inputs at order 13.
            if n < 13:
                batch.append((n, table))
        library.extend(batch)
    print("rooted shapes through 13", tested)


def boundary():
    n, table = 1, add_root([], 7)
    for h in range(1, 8):
        n, table = 3 * n + 1, add_root([table] * 3, 7)
        check(table, n)
        a = (n - h + 1) // 2
        if counts(table, h - 1) >> a & 1:
            raise ArithmeticError(("unexpected coloring", h, n, a))
        print("height", h, "order", n, "size", a, "needs", h)


def carries():
    for p in range(-25, 26):
        for q in range(-25, 26):
            for b in range(-20, 21):
                a = 2 - p - 3*q - 2*b
                cost = 2 * (abs(a) + abs(b))
                rhs = 2 + abs(2*q - 1) - abs(2*p - 1) + abs(a + q%2 - p%2)
                if cost < rhs:
                    raise ArithmeticError(("carry inequality", p, q, a, b))
    print("carry inequality passed")


if __name__ == "__main__":
    carries()
    all_shapes()
    boundary()
