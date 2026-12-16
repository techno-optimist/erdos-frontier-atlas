"""Check the six-row guarantee by extending all prefixes with no allowed move."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path


def require(ok, problem):
    if not ok:
        raise ValueError(problem)


F = tuple((1 << i) - 1 for i in range(7))


def changed(i, j, x, y):
    """Shift two disjoint sets to row zero."""
    if not (0 < x < F[i] and 0 < y < F[j]) or x & y:
        return None
    result = list(F)
    result[0] = x | y
    result[i] ^= x
    result[j] ^= y
    return tuple(sorted(result))


def signatures():
    path = Path(__file__).with_name("choices.txt")
    menu = {tuple(map(int, line.split())) for line in path.read_text().splitlines()}
    require(len(menu) == 129, "wrong menu size")
    moves = defaultdict(set)
    reached = set()
    for j in range(3, 7):
        for i in range(2, j):
            for x in range(1, F[i]):
                for y in range(1, F[j]):
                    sig = changed(i, j, x, y)
                    if sig in menu:
                        require(set(F[1:]) - set(sig) == {F[i], F[j]}, "single-row result")
                        moves[i, j, x].add(y)
                        reached.add(sig)
    require(menu == reached, "bad signature")
    return moves


def rows(i):
    """Colours 0, 1 and 2 are the three largest trees, 3 is the rest."""
    for assignment in product(range(4), repeat=i):
        if 0 not in assignment:
            continue
        values = [0, 0, 0, 0]
        for bit, group in enumerate(assignment):
            values[group] |= 1 << bit
        yield tuple(values)


@lru_cache(None)
def extend(components, mask):
    """Update one colour's connectivity partition of the six columns."""
    neighbours = [v for v in range(6) if mask >> v & 1]
    if len(neighbours) < 2:
        return components
    merge = {components[v] for v in neighbours}
    if len(merge) < len(neighbours):
        return None
    return tuple(min(merge) if c in merge else c for c in components)


def replay(moves):
    patterns = {i: list(rows(i)) for i in range(1, 7)}
    # Bit b is set if row pattern b contains the indicated mask for that group.
    matches = defaultdict(int)
    for j, options in patterns.items():
        for b, candidate in enumerate(options):
            for group, mask in enumerate(candidate):
                matches[j, group, mask] |= 1 << b

    @lru_cache(None)
    def stop(i, j, candidate):
        """Later patterns at j giving a move together with this earlier row i."""
        hit = 0
        for a, x in enumerate(candidate):
            for y in moves[i, j, x]:
                for b in range(4):
                    if a != b:
                        hit |= matches[j, b, y]
        return hit

    states = [((), (tuple(range(6)),) * 3, 0, 0)]
    counts = []
    for j in range(1, 7):
        children = []
        for prefix, parts, misses1, misses2 in states:
            options = (1 << len(patterns[j])) - 1
            for i, old in enumerate(prefix, 1):
                options &= ~stop(i, j, old)
            if misses1 == 2:
                options &= ~matches[j, 1, 0]
            if misses2 == 4:
                options &= ~matches[j, 2, 0]
            while options:
                bit = options & -options
                options -= bit
                candidate = patterns[j][bit.bit_length() - 1]
                new = tuple(extend(parts[t], candidate[t]) for t in range(3))
                if None not in new:
                    children.append((prefix + (candidate,), new, misses1 + (candidate[1] == 0),
                                     misses2 + (candidate[2] == 0)))
        counts.append(len(children))
        states = children
    return counts, states


if __name__ == "__main__":
    allowed = signatures()
    counts, survivors = replay(allowed)
    print("Surviving prefixes", counts)
    require(not survivors and counts == [1, 7, 163, 566, 492, 0], "unexpected search")
    require(changed(2, 4, 1, 5) is None, "overlap accepted")
    omitted = (1, 1, 3, 14, 15, 23, 63)
    for (i, j, x), choices in allowed.items():
        choices.difference_update([y for y in choices if changed(i, j, x, y) == omitted])
    _, survivors = replay(allowed)
    require(len(survivors) == 1, "missing negative control")
    print("One pattern survives when the first signature is removed")
