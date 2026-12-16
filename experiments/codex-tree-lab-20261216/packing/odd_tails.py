"""Exceptional column counts and parity for odd-tails.md. Python 3.9+."""

from collections import Counter, defaultdict


def require(condition):
    if not condition:
        raise ArithmeticError("odd tail check failed")


def check(t, parity):
    r = 2 * t
    # Z_j has identifier j. Y has identifier 0.
    spare = [("x", 1), ("y", 0)] if not parity else [("y", t)]
    for j in range(1, t + 1):
        spare.append(("x", 2 * j))
        if j < t or parity:
            spare.append(("y", j % t))
    require(len(set(spare)) == len(spare) == r + 1)
    require(all(u == "x" for u, _ in spare[parity::2]))
    hit = defaultdict(list)
    for (a, u), (b, v) in zip(spare, spare[1:]):
        require(a != b)
        if a == "x":
            hit[v].append(u)
        else:
            hit[u].append(v)
    counts = Counter(x for positions in hit.values() for x in positions)
    for j in range(1, t + parity):
        add = 2 * j + 1 if j < t else 1
        hit[j].append(add)
        counts[add] += 1
        counts[2 * j] -= 1
        perm = list(range(1, r + 1))
        perm[2 * j - 1], perm[-1] = perm[-1], perm[2 * j - 1]
        require(perm[-1] == 2 * j)
        require(all((a - b) % 2 for a, b in zip(perm, perm[1:])))
    require(counts == Counter(range(1, r + 1)))
    for j, positions in hit.items():
        if 0 < j < t:
            require(sorted(positions) == [2 * j, 2 * j + 1, 2 * j + 2])
        elif parity and j == 0:
            require(positions == [r])
        else:
            require(sorted(positions) == [1, 2])


if __name__ == "__main__":
    for t in range(2, 202):
        for parity in (0, 1):
            check(t, parity)
    print("400 spare paths and exceptional column patterns")
