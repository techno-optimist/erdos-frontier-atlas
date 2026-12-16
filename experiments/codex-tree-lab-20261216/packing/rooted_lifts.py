"""Signed Walecki lifting for rooted-lifts.md. Run python3 -IB rooted_lifts.py."""

from collections import Counter
from itertools import permutations
from random import Random


def check(ok):
    if not ok:
        raise ArithmeticError("signed Walecki verification failed")


def projected(m, i, t):
    """Label class of position t, where 0 is the position of infinity."""
    if not t:
        return None
    j = min(t, 2 * m + 1 - t)
    return (i + (j // 2 if j % 2 else -(j // 2))) % m


def solve(rows):
    """Each equation is an integer bit mask and a right-hand bit. Require full rank."""
    basis = {}
    for mask, bit in rows:
        while mask:
            pivot = mask.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = mask, bit
                break
            other, rhs = basis[pivot]
            mask ^= other
            bit ^= rhs
        else:
            raise ArithmeticError("dependent intervals")
    answer = 0
    for pivot in sorted(basis):
        mask, bit = basis[pivot]
        if (bin(mask & answer).count("1") ^ bit) & 1:
            answer |= 1 << pivot
    return answer


def tree_solve(m, rows):
    """Solve parity equations with at most two occurrences per variable."""
    ground = len(rows)
    neighbors = [[] for _ in range(ground+1)]
    rhs = [bit for _, bit in rows] + [0]
    first = [-1] * (m*m)
    for i, (keys, _) in enumerate(rows):
        for key in keys:
            j = first[key]
            if j == -1:
                first[key] = i
            else:
                check(j >= 0 and i != j)
                neighbors[i].append((j, key))
                neighbors[j].append((i, key))
                first[key] = -2
    for key, i in enumerate(first):
        if i >= 0:
            neighbors[i].append((ground, key))
            neighbors[ground].append((i, key))

    seen = {ground}
    order = [ground]
    tree = []
    for parent in order:
        for i, key in neighbors[parent]:
            if i not in seen:
                seen.add(i)
                order.append(i)
                tree.append((i, parent, key))
    # A missed component would give a dependence by summing its rows.
    check(len(tree) == ground)
    values = bytearray(m*m)
    for i, parent, key in reversed(tree):
        values[key] = rhs[i]
        rhs[parent] ^= rhs[i]
    return values


def lift(m, k, positions, signs, *, gaussian=False):
    """Return cycles indexed by i=0,...,m-1 on labels 0,...,2m, infinity=2m.

    positions[i] gives two distinct cycle positions from 0,...,2m, position 0
    being infinity. The unordered projected pairs must be all edges {x,x-k}
    modulo m with one replaced by infinity paired with one of its endpoints.
    signs[i] gives two bits in the same order, ignored at infinity.
    A finite label at position t is projected(m,i,t) + m * its sign.
    """
    n = 2 * m + 1
    check(0 < 2 * k < m and len(positions) == len(signs) == m)
    target = {frozenset((x, (x - k) % m)) for x in range(m)}
    spoke = []
    paths, equations = [], []
    # The variable for a class edge is the change of sign on the first path.
    # Its occurrence on the second path must have the complementary value.
    multiplicity = Counter()
    for i in range(m):
        u, v = positions[i]
        check(0 <= u < n and 0 <= v < n and u != v)
        classes = [projected(m, i, t) for t in (u, v)]
        if None in classes:
            spoke.extend(x for x in classes if x is not None)
        else:
            target.remove(frozenset(classes))
        path = [projected(m, i, t) for t in range(1, m + 1)]
        edges = []
        for a, b in zip(path, path[1:]):
            index = min(a, b) * m + max(a, b)
            edges.append((index, multiplicity[index]))
            multiplicity[index] += 1
        paths.append((path, edges))
        if u and v:
            lo, hi = sorted(min(t, n - t) for t in (u, v))
            keys = []
            bit = signs[i][0] ^ signs[i][1] ^ (u > m) ^ (v > m)
            for index, complement in edges[lo - 1:hi - 1]:
                keys.append(index)
                bit ^= complement
            equations.append((keys, bit))
    check(len(spoke) == len(target) == 1 and spoke[0] in next(iter(target)))
    check(len(multiplicity) == m * (m - 1) // 2 and all(v == 2 for v in multiplicity.values()))

    if gaussian:
        number = solve((sum(1 << key for key in keys), bit)
                       for keys, bit in equations)
        values = [(number >> key) & 1 for key in range(m*m)]
    else:
        values = tree_solve(m, equations)
    cycles = []
    for i, (path, edges) in enumerate(paths):
        changes = [0]
        for index, complement in edges:
            changes.append(changes[-1] ^ complement ^ values[index])
        # Use the first requested finite position to choose the starting sign.
        which = 0 if positions[i][0] else 1
        t = positions[i][which]
        start = signs[i][which] ^ (t > m) ^ changes[min(t, n - t) - 1]
        first = [v + m * (start ^ flip) for v, flip in zip(path, changes)]
        cycles.append([2 * m] + first + [(v + m) % (2 * m) for v in reversed(first)])
    verify(m, positions, signs, cycles)
    return cycles


def verify(m, positions, signs, cycles):
    n = 2 * m + 1
    edges = set()
    for i, row in enumerate(cycles):
        check(row[0] == n - 1 and set(row) == set(range(n)) and len(row) == n)
        for t in range(1, n):
            # Read the odd position representing this class directly.
            j = t if t % 2 else n - t
            check(row[t] % m == (i + (j - 1) // 2) % m)
        for t, s in zip(positions[i], signs[i]):
            if t:
                check(row[t] // m == s)
        for a, b in zip(row, row[1:] + row[:1]):
            edges.add((min(a, b), max(a, b)))
    check(len(cycles) == m and len(edges) == n * (n - 1) // 2)


def rank_test(m, k):
    """Modulo translation, the infinity assignment can always be in cycle zero."""
    intervals = []
    for i in range(1, m):
        path = [projected(m, i, t) for t in range(1, m + 1)]
        prefixes = {path[0]: 0}
        for a, b in zip(path, path[1:]):
            edge = min(a, b) * m + max(a, b)
            prefixes[b] = prefixes[a] ^ (1 << edge)
        intervals.append([prefixes[x] ^ prefixes[(x - k) % m] for x in range(m)])
    count = 0
    for perm in permutations(range(m)):
        basis = {}
        for row, x in zip(intervals, perm):
            mask = row[x]
            while mask:
                pivot = mask.bit_length()
                if pivot not in basis:
                    basis[pivot] = mask
                    break
                mask ^= basis[pivot]
            else:
                raise ArithmeticError("dependent intervals")
        count += 1
    return count


def main():
    counts = []
    for m in range(3, 8):
        counts.append(sum(rank_test(m, k) for k in range(1, (m + 1) // 2)))
    print("all interval assignments at m = 3,...,7", counts)
    print("noncoprime odd case m = 9, k = 3", rank_test(9, 3))

    rng = Random(20261216)
    tests = 0
    for m in range(3, 33):
        for k in range(1, (m + 1) // 2):
            for trial in range(2):
                labels = list(range(m))
                rng.shuffle(labels)
                special = rng.randrange(m)
                positions, signs = [], []
                used = Counter()
                for i, x in enumerate(labels):
                    classes = [x, (x - k) % m]
                    if i == special:
                        classes[rng.randrange(2)] = None
                    p, s = [], []
                    for v in classes:
                        if v is None:
                            p.append(0)
                            s.append(0)
                        else:
                            t = 2 * ((v - i) % m) + 1
                            p.append(t if rng.randrange(2) else 2 * m + 1 - t)
                            s.append(used[v] if trial == 0 else rng.randrange(2))
                            used[v] += 1
                    positions.append(p)
                    signs.append(s)
                cycles = lift(m, k, positions, signs)
                # A different sign solution can produce different cycles.
                lift(m, k, positions, signs, gaussian=True)
                if trial == 0:
                    check(len({row[t] for row, pair in zip(cycles, positions)
                               for t in pair}) == 2 * m)
                tests += 1
    print("full cycle and sign checks", tests)


if __name__ == "__main__":
    main()
