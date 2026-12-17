"""An online path-or-star strategy for a clique with independent neighbors."""
from functools import lru_cache
from itertools import combinations


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


def paths(rows, *, lexical=False):
    """Pick an edge per neighborhood. Maintain a disjoint union of paths.

    A bit in used has already acquired degree two. Each path component has
    two endpoints, linked to one another in ends. Never close a cycle.
    """
    def grow(i, used, ends, selected):
        if i == len(rows):
            if len(ends) == 2:
                yield selected
            return
        choices = []
        for p, q in combinations(bits(rows[i] & ~used), 2):
            if ends.get(p) == q:
                continue
            a, b = ends.get(p, p), ends.get(q, q)
            changed = {v: w for v, w in ends.items() if v not in (p, q)}
            changed[a], changed[b] = b, a
            closed = used | (p if p in ends else 0) | (q if q in ends else 0)
            choices.append((len(changed), p | q, closed, changed))
        # Try merging components first. This ordering is immaterial to completeness.
        choices.sort(key=lambda x: x[:1] if lexical else x[:2])
        for _, chosen, closed, changed in choices:
            yield from grow(i + 1, closed, changed, selected + (chosen,))

    yield from grow(0, 0, {}, ())


def after(rows, chosen):
    """Bit zero denotes the former clique vertex with two neighbors."""
    return tuple(((r ^ p) << 1) | 1 for r, p in zip(rows[1:], chosen[1:]))


@lru_cache(maxsize=65536)
def strategy(rows):
    """Return a path choice that leaves *every* continuation possible.

    None means the online test fails. An empty tuple is the success value
    on an empty graph.
    """
    if not rows:
        return ()
    if strategy(rows[:-1]) is None:
        return None
    for chosen in paths(rows):
        if strategy(after(rows, chosen)) is not None:
            return chosen
    return None


def capacity(rows, length):
    """Necessary test for a run of length paths starting at the largest order."""
    union = 0
    for row in rows:
        union |= row
    degrees = [sum(bool(r & p) for r in rows) for p in bits(union)]
    return sum(min(length, d // 2) for d in degrees) >= length * (len(rows) - length)
