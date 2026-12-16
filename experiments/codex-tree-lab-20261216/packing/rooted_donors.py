"""Integer checks and fixed-layout obstructions for rooted-donors.md. Python 3.9+."""

from functools import lru_cache
from itertools import combinations


def check(ok):
    if not ok:
        raise ArithmeticError("donor check failed")


# At key (order, d), one row per tree of order 3,5,...,2m+1. The omitted star neighbor is 0.
WITNESSES = {
    (9, 2): """
        02 06
        03 04 23 35
        01 07 12 13 24 26
        05 08 14 15 16 17 25 34
    """,
    (11, 2): """
        03 07
        02 12 14 19
        04 05 06 16 25 36
        01 13 23 24 28 37 45 46
        08 09 0A 15 17 18 26 27 34 35
    """,
    (17, 3): """
        01 02
        0A 18 48 4A
        06 0C 25 2B 45 4C
        04 0B 23 28 56 5B 67 78
        05 14 15 16 1B 29 2E 37 47 69
        08 09 1A 27 2C 34 35 36 3D 49 57 6A
        03 07 19 1C 1E 1F 24 2D 3A 46 58 5A 68 79
        0D 0E 0F 0G 12 13 17 1D 26 2A 38 39 3B 3C 4B 59
    """,
    (17, 4): """
        01 06
        02 05 56 57
        03 0C 13 19 1D 3B
        08 0D 17 18 1C 24 48 4A
        0A 0B 12 14 1B 36 38 3A 45 49
        07 0E 23 25 28 2A 2B 2C 34 37 46 79
        04 09 15 16 1E 29 39 3C 3D 4B 67 68 69 6A
        0F 0G 1A 1F 26 27 2D 2E 35 47 4C 58 59 5A 5B 78
    """,
    (17, 5): """
        58 5B
        3B 23 29 3D
        37 3C 3A 01 18 17
        03 46 13 1B 36 05 1A 49
        08 48 0E 07 16 25 59 12 1C 68
        0D 24 34 04 06 57 0B 79 2C 38 35 4A
        02 09 56 6A 47 1F 26 2B 2D 0C 15 1E 28 67
        27 5A 14 1D 2A 4C 69 78 0A 2E 39 45 0F 0G 19 4B
    """,
    (17, 6): """
        34 3B
        17 18 1A 1C
        04 08 0A 47 49 4C
        06 2B 2C 36 56 59 5B 6A
        01 05 0C 12 29 2D 35 45 57 58
        02 07 09 0D 15 16 1B 39 46 4A 67 78
        03 0B 0F 13 23 24 28 2A 2E 37 3D 5A 68 79
        0E 0G 14 19 1D 1E 1F 25 26 27 38 3A 3C 48 4B 69
    """,
    (17, 7): """
        13 15
        0B 14 19 4B
        24 27 2A 34 38 68
        02 08 0D 45 57 69 78 79
        05 07 09 16 29 2B 2C 56 58 5A
        03 06 0E 12 26 28 39 3A 3B 3D 46 67
        01 04 0C 0F 17 1A 25 2D 2E 35 36 3C 48 5B
        0A 0G 18 1B 1C 1D 1E 1F 23 37 47 49 4A 4C 59 6A
    """,
}


def shape(edges):
    """Root at every available vertex. Return None unless the edges form a tree."""
    adj = {}
    for x, y in edges:
        if x == y or y in adj.get(x, set()):
            return None
        adj.setdefault(x, set()).add(y)
        adj.setdefault(y, set()).add(x)
    if len(adj) != len(edges)+1:
        return None
    seen, todo = set(), [min(adj)]
    while todo:
        x = todo.pop()
        if x not in seen:
            seen.add(x)
            todo.extend(adj[x] - seen)
    if len(seen) != len(adj):
        return None

    def code(x, parent):
        return tuple(sorted(code(y, x) for y in adj[x] if y != parent))
    return min(code(x, None) for x in adj)


def neighbors(edges, v):
    return frozenset(x+y-v for x, y in edges if v in (x, y))


def host(n):
    return {(u, v) for u in range(n) for v in range(u+1, n-u)}


def decode(source):
    rows = []
    for line in source.strip().splitlines():
        row = [tuple(int(c, 17) for c in edge) for edge in line.split()]
        check(len(row) == 2*len(rows)+2 and shape(row) is not None)
        rows.append(row)
    edges = [edge for row in rows for edge in row]
    check(len(edges) == len(set(edges)) and set(edges) == host(2*len(rows)+1))
    return rows


def transfers(rows, w, leaf_rule):
    """Return the first choice found for each sum. A bit identifies a donor."""
    result = {}
    for v in range(2*len(rows)+1):
        if v == w:
            continue
        at = {0: 0}
        for i, row in enumerate(rows[:-1]):
            n = neighbors(row, v)
            if not n or w in n and not (leaf_rule and len(neighbors(row, w)) == 1):
                continue
            for k, choice in list(at.items()):
                at[k+len(n)] = choice | (1 << i)
        for k, choice in at.items():
            result[k] = (v, choice)
    return result


def assemble(rows, w, k, v, choice):
    """Verify the edge partition and shapes after an actual simultaneous trade."""
    x = 2*len(rows)+1
    ends = set(range(x)) - {w}
    double = {(x, u) for u in ends}
    for i, row in enumerate(rows[:-1]):
        if not (choice >> i & 1):
            continue
        n = neighbors(row, v)
        double.update((v, u) for u in n)
        rename = {v: x}
        if w in n:
            check(len(neighbors(row, w)) == 1)
            rename[w] = x-1
        replacement = [(rename.get(a, a), rename.get(b, b)) for a, b in row]
        check(shape(replacement) == shape(row))
        for u in n:
            double.remove((x, rename.get(u, u)))
    check((x, v) in double)
    check(len(double) == x-1 and shape(double) is not None)
    check(len(neighbors(double, v)) == k+1 and len(neighbors(double, x)) == x-1-k)
    original = host(x) | {(u, x) for u in ends}
    final = list(double)
    for i, row in enumerate(rows):
        if choice >> i & 1:
            rename = {v: x}
            if w in neighbors(row, v):
                rename[w] = x-1
            final.extend((rename.get(a, a), rename.get(b, b)) for a, b in row)
        else:
            final.extend(row)
    check(len(final) == len(original) and
          {tuple(sorted(edge)) for edge in final} == original)


def subsets(values, n):
    for members in combinations(values, n):
        yield frozenset(members)


def arbitrary_spokes(rows, d):
    """Search all partial trades centered at x and v, for w=0."""
    old = 2*len(rows)+1
    forms = [shape(row) for row in rows]
    tests = 0

    @lru_cache(None)
    def valid(i, v, lost, gained):
        retained = [(x, y) for x, y in rows[i]
                    if v not in (x, y) or x+y-v not in lost]
        return shape(retained + [(old, u) for u in gained]) == forms[i]

    for v in range(1, old):
        local = [neighbors(row, v) for row in rows[:-1]]
        for k in (d, old-2-d):
            for lost in subsets(set().union(*local), k):
                parts = [(i, s & lost) for i, s in enumerate(local) if s & lost]
                parts.sort(key=lambda p: len(p[1]))

                def place(j, slots):
                    if j == len(parts):
                        return not slots
                    i, give = parts[j]
                    return any(valid(i, v, give, take) and place(j+1, slots-take)
                               for take in subsets(slots, len(give)))

                omitted = (set(range(1, old)) - {v} - lost) if 0 in lost else (0,)
                for z in sorted(omitted):
                    slots = (lost | {z}) - {0}
                    check(len(slots) == k)
                    tests += 1
                    if place(0, slots):
                        return True, tests
    return False, tests


def capacities(d):
    """Enumerate all nondecreasing positive lists relevant to the capacity bound."""
    counts = [0]*15
    forbidden = (1 << d) | (1 << (15-d))

    def visit(first, length, mass, sums):
        counts[mass] = max(counts[mass], length)
        if length == 7:
            return
        for b in range(first, 15-mass):
            more = sums | (sums << b)
            if not more & forbidden:
                visit(b, length+1, mass+b, more)

    visit(1, 0, 0, 1)
    return [max(counts[:j+1]) for j in range(15)]


def weighted(rows, w, sums):
    """Check the analytic inequalities even on instances outside the guarantee."""
    m = len(rows)
    n = 2*m + 1
    total = [sum(len(neighbors(row, v)) for row in rows[:-1]) for v in range(n)]
    # For each size s the minimum in (4) occurs at the s smallest positive totals.
    active = sorted(x for x in total if x)
    for s in range(len(active)+1):
        check(2*sum(active[:s]) >= s*s-3*s)
    eligible = [[len(neighbors(row, v)) for row in rows[:-1]
                 if v != w and w not in neighbors(row, v) and neighbors(row, v)]
                for v in range(n)]
    z = max(j for j in range(m) if j*(j+1) <= 2*m-2)
    lower = (m-1)*(m-2) + m-1-z
    check(sum(3-x for row in eligible for x in row) >= lower)
    leaves = [row.count(1) for row in eligible]
    mass = sum(leaves)
    check(mass >= m-1-z)
    for d in range(2, m):
        if d in sums:
            continue
        weighted_sum = sum(q*s for q, s in zip(leaves, total))
        check(weighted_sum <= 2*(d+1)*mass)
        check((2*weighted_sum + 3*mass)*(d-1) >= mass**2)
        check(mass <= (d-1)*(4*d+7))
        if d % 2 == 0:
            check(lower <= 4*m*(d-1))


def main():
    cap = [len(neighbors(host(17), v)) - 1 - (v == 0) for v in range(17)]
    for d, total, cutoff in ((3, 56, 6), (4, 53, 9), (5, 58, 5)):
        table = capacities(d)
        check(sum(table[x] for x in cap) == total)
        check(all(63-3*c//2 > total-table[c] for c in range(cutoff+1)))
        print("d", d, "capacity", table, "sum", total)

    count = 0
    for (order, d), source in WITNESSES.items():
        rows = decode(source)
        n = 2*len(rows)+1
        check(n == order)
        missing = transfers(rows, 0, n != 11)
        check(d not in missing and n-2-d not in missing)
        print("H", n, "d", d, "sums", sorted(missing))
        for w in range(n):
            for leaf_rule in (False, True):
                cases = transfers(rows, w, leaf_rule)
                if not leaf_rule:
                    weighted(rows, w, cases)
                if n == 17 or (n == 11 and leaf_rule):
                    check(1 in cases and 2 in cases)
                for k, (v, selected) in cases.items():
                    assemble(rows, w, k, v, selected)
                    count += 1
        possible, trials = arbitrary_spokes(rows, d)
        print("partial", possible, "tested", trials)
        check(possible == (d < 5))
        if d >= 5:
            check(trials == {5: 13911, 6: 8338, 7: 20783}[d])
    check(count == 2376)
    print("assembled", count)


if __name__ == "__main__":
    main()
