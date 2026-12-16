"""Construct and test legal path arms, read from largest to smallest rank."""

from itertools import product
from random import Random


def chains(ranks, f, difference):
    """One spare rank, two paths differing by at most two in size."""
    w = {}
    sign, above = 1, None
    for i in reversed(ranks):
        if above is not None and f.get(i) == above:
            sign = -sign
        w[i], above = sign, i
    total = sum(w.values())
    if difference == 2 and abs(total) == 1:
        spare = next(i for i in ranks if w[i] == -total)
    else:
        running = total
        for spare in ranks:
            if abs(running - w[spare]) == difference:
                break
            running -= 2 * w[spare]
            w[spare] *= -1
        else:
            raise ArithmeticError("no cut")
    del w[spare]

    # Only the immediate predecessor of the original spare might be bad.
    k = ranks.index(spare)
    if k:
        i = ranks[k - 1]
        for j in ranks[k + 1:]:
            if w[j] != w[i]:
                continue
            if f.get(i) != j:
                break
            w[spare] = w.pop(j)
            i, spare = spare, j
    pair = [[i for i in reversed(ranks) if w.get(i) == s] for s in (-1, 1)]
    return sorted(pair, key=len), spare


def grouped(ranks, f, sizes):
    """Return grouped arms and one spare, using the three-arm bridge if needed."""
    n = len(ranks)
    m = (n - 1) // 2
    sizes = sorted(sizes)
    if not sizes:
        return [], ranks[0]
    if sizes[-1] >= m:
        pair, spare = chains(ranks, f, abs(2*sizes[-1] - n + 1))
        return [p for p in pair if p], spare
    c, b, a = sizes
    if a == c:
        color = {}
        for i in reversed(ranks):
            color[i] = 1 - color.get(f.get(i), 0)
        larger = int(2 * sum(color.values()) >= n)
        first = [i for i in reversed(ranks) if color[i] == larger][:a]
        used = set(first)
        pair, spare = chains([i for i in ranks if i not in used], f, 0)
        return [first] + pair, spare

    pair, spare = chains(ranks, f, (n - 1) % 2)
    low, high = sorted(pair, key=lambda p: p[b])  # B, A in the proof
    s = c if f.get(low[b]) != high[-c-1] else a
    return [high[-s:], low[:b], high[:-s] + low[b:]], spare


def place(arms, f):
    """Use ranks 1,...,sum(arms), fresh root above. f is a partial dictionary."""
    parts = sorted(([k] for k in arms), key=sum)
    n = sum(arms)
    if not parts or parts[0] != [1] or sum(parts[-1]) > (n+1)//2:
        raise ValueError("need a centroid with a direct leaf")
    parts.pop(0)
    m = (n-1)//2
    while len(parts) > 3 and sum(parts[-1]) < m:
        parts = sorted([parts[0] + parts[1]] + parts[2:], key=sum)
    if parts and sum(parts[-1]) >= m:
        parts = [[s for group in parts[:-1] for s in group], parts[-1]]
        parts = [p for p in parts if p]
    paths, spare = grouped(list(range(1, n+1)), f, list(map(sum, parts)))
    out = [[spare]]
    for path, sizes in zip(sorted(paths, key=len), sorted(parts, key=sum)):
        start = 0
        for k in sizes:
            out.append(path[start:start+k])
            start += k
    return out


def verify(arms, f):
    paths = place(arms, f)
    if sorted(map(len, paths)) != sorted(arms):
        raise ValueError(("wrong paths", arms, paths, f))
    if sorted(i for p in paths for i in p) != list(range(1, sum(arms)+1)):
        raise ValueError(("wrong ranks", arms, paths, f))
    for p in paths:
        for j, i in zip(p, p[1:]):
            if i >= j or f.get(i) == j:
                raise ValueError(("bad edge", arms, paths, f))


def partitions(n, cap):
    if n == 0:
        yield ()
    for k in range(1, min(n, cap) + 1):
        for tail in partitions(n - k, k):
            yield (k,) + tail


def main():
    for n in range(1, 10):
        arms = [(1,) + sizes for sizes in partitions(n-1, (n+1)//2)]
        tested = 0
        for parents in product(*(range(i+1, n+1) for i in range(1, n))):
            f = dict(enumerate(parents, 1))
            for sizes in arms:
                verify(sizes, f)
                tested += 1
        print(n, "ranks", tested, "checks", flush=True)
    rng = Random(20261216)
    for _ in range(1000):
        sizes = [rng.randint(1, 20) for _ in range(rng.randint(3, 9))]
        if 2*max(sizes) > sum(sizes)+2:
            sizes.append(max(sizes))
        n = sum(sizes) + 1
        f = {i: rng.randint(i+1, n) for i in range(1, n) if rng.randrange(4)}
        verify(sizes+[1], f)
    print("1000 larger partial lists passed")


if __name__ == "__main__":
    main()
