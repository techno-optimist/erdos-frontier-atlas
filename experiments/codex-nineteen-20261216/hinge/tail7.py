"""Classify the graphs admitting a descending 6,4,2 star decomposition."""
from collections import Counter, defaultdict
from itertools import combinations, product

# In integer keys the centres are A, B, C in decreasing star order.
# Bits 0, 1, 2 record AB, AC, BC. At bit 3*m, a three-bit field
# counts low vertices with nonzero neighbourhood mask m on A, B, C.
ONLINE = frozenset({
    4194838, 2130517, 2130957, 4194837, 4194891, 4195331,
    2101847, 2102287, 2359391, 2359831, 2130071, 2130511,
    2130951, 4194391, 4194831,
})
OFFLINE = ONLINE | frozenset({
    4195338, 2102294, 2130518, 2130958, 2102293, 2359891, 2360331,
})


def key(rows, inner):
    """Encode a valid three-centre position in path_prefix.py order C, B, A."""
    c, b, a = rows
    _, y, z = inner
    total = ((z >> 1) & 1) | ((z & 1) << 1) | ((y & 1) << 2)
    low = a | b | c
    while low:
        bit = low & -low
        low -= bit
        m = bool(a & bit) + 2 * bool(b & bit) + 4 * bool(c & bit)
        total += 1 << (3 * m)
    return total


def need(ok, message):
    if not ok:
        raise ValueError(message)


def hosts():
    """Choose centre edges, then columns of the independent incidence matrix."""
    for e in product((0, 1), repeat=3):
        ab, ac, bc = e
        margins = (6 - ab - ac, 4 - bc, 2)
        inside = tuple(p for p, present in zip(((0, 1), (0, 2), (1, 2)), e) if present)
        # Add masks 7,6,5,4,3,2,1 in order with all possible multiplicities.
        def add(m, left, counts):
            if m == 0:
                if not any(left):
                    yield counts
                return
            support = [i for i in range(3) if m >> i & 1]
            for n in range(1 + min(left[i] for i in support)):
                rest = tuple(left[i] - n * ((m >> i) & 1) for i in range(3))
                yield from add(m - 1, rest, (n,) + counts)

        for x in add(7, margins, ()):
            masks = [m for m, n in enumerate(x, 1) for _ in range(n)]
            edges = inside + tuple((i, j) for j, m in enumerate(masks, 3)
                                   for i in range(3) if m >> i & 1)
            need(len(edges) == len(set(edges)) == 12, 'host size')
            yield e, x, edges


def encode(e, x):
    """Check the two equivalent conventions for encoding a host."""
    ab, ac, bc = e
    value = ab + 2 * ac + 4 * bc + sum(n << (3*m) for m, n in enumerate(x, 1))
    masks = [m for m, n in enumerate(x, 1) for _ in range(n)]
    rows = tuple(sum(1 << i for i, m in enumerate(masks) if m >> j & 1)
                 for j in (2, 1, 0))
    inner = (2*bc + 4*ac, bc + 4*ab, ac + 2*ab)
    need(key(rows, inner) == value, 'key convention')
    return value


def shape(edges):
    """Canonical tree name, or None for an edge set that is not a tree."""
    adj = defaultdict(list)
    for x, y in edges:
        adj[x].append(y)
        adj[y].append(x)
    if len(adj) != len(edges) + 1:
        return None
    seen = set()
    todo = [next(iter(adj))]
    while todo:
        v = todo.pop()
        if v not in seen:
            seen.add(v)
            todo.extend(adj[v])
    if len(seen) != len(adj):
        return None

    def word(v, parent):
        return '(' + ''.join(sorted(word(w, v) for w in adj[v] if w != parent)) + ')'

    return min(word(v, None) for v in adj)


def catalogue(n):
    """Add one leaf at a time to a representative of each smaller shape."""
    trees = {shape(((0, 1),)): ((0, 1),)}
    for v in range(2, n):
        grown = {}
        for t in trees.values():
            for parent in range(v):
                edges = t + ((parent, v),)
                grown.setdefault(shape(edges), edges)
        trees = grown
    return set(trees)


def path(n):
    return shape([(v, v+1) for v in range(n-1)])


def star(n):
    return shape([(0, v) for v in range(1, n)])


P, S = path(7), star(7)
Y = shape([(0, 1), (0, 2), (0, 3), (1, 4), (2, 5), (3, 6)])
M = shape([(0, 1), (0, 2), (0, 3), (3, 4), (4, 5), (4, 6)])
N = shape([(0, 1), (0, 2), (0, 3), (3, 4), (3, 5), (5, 6)])
D = shape([(0, 1), (0, 2), (0, 3), (0, 4), (4, 5), (4, 6)])
P5, F5, S5 = 1, 2, 4
FIVE = {path(5): P5, shape([(0, 1), (0, 2), (0, 3), (3, 4)]): F5, star(5): S5}
ALL = P5 | F5 | S5


def moves(edges):
    """For each first placement, compute the complete menu at order 5."""
    for first in combinations(edges, 6):
        t = shape(first)
        if t is None:
            continue
        rest = tuple(e for e in edges if e not in first)
        mask = 0
        for a, b in combinations(rest, 2):
            # The two last edges must form the unique tree of order 3.
            if not set(a).intersection(b):
                continue
            middle = tuple(e for e in rest if e != a and e != b)
            mask |= FIVE.get(shape(middle), 0)
            if mask == ALL:
                break
        yield t, mask


def supports(edges):
    choices = defaultdict(set)
    for t, mask in moves(edges):
        choices[t].add(mask)
    return choices


def succeeds(choices, requests, allowed, online):
    for t in requests:
        if online:
            if not any(m & allowed == allowed for m in choices[t]):
                return False
        else:
            pooled = 0
            for m in choices[t]:
                pooled |= m
            if pooled & allowed != allowed:
                return False
    return True


def rules(e, x):
    """Return online and offline answers from the small table in TAIL7.md."""
    ab, ac, bc = e
    _, _, d, c, f, g, h = x
    if not h:
        return False, False
    if sum(e) == 3:
        both = d + f + g + h >= 2
        return both, both
    if sum(e) == 2:
        online = d >= 1 and (h == 2 or (ab and bc and f == 1))
        offline = (online or (bc and c and d >= 2)
                   or (bc and f and d >= 1) or (ab and ac and g and d >= 1))
        return bool(online), bool(offline)
    return False, e == (0, 1, 0) and h == 2 and d >= 2


def examples(seven):
    # Each step changes one edge. Lowercase labels denote low vertices.
    first = 'AB AC BC Aa Ab Ac Ad Bb Bc Be Cd Ce'
    second = first.replace('BC', 'Bd')
    third = second.replace('Ab', 'Ae')
    menus = []
    for word in (first, second, third):
        edges = [tuple(e) for e in word.split()]
        choices = supports(edges)
        need(succeeds(choices, (P, S), ALL, True), 'example at orders 7 and 5')
        menus.append(choices)
    need(not menus[0][Y], 'subdivided claw should be absent')
    need(succeeds(menus[1], seven, ALL, False), 'second example offline')
    need(all(succeeds(menus[1], seven, mask, True) for mask in (3, 5, 6)), 'two-item menus')
    freq = Counter(mask for t, mask in moves([tuple(e) for e in second.split()]) if t == M)
    need([freq[m] for m in range(8)] == [2, 2, 4, 13, 0, 1, 2, 0], 'middle example counts')
    need(succeeds(menus[2], seven, ALL, True), 'third example online')


def check():
    seven = catalogue(7)
    need(len(seven) == 11 and {P, S, Y, M, N, D} <= seven, 'seven-tree catalogue')
    need(len(FIVE) == 3 and catalogue(5) == set(FIVE), 'five-tree catalogue')
    examples(seven)
    rows = defaultdict(Counter)
    by_order = defaultdict(Counter)
    seen, online_keys, offline_keys = set(), set(), set()
    winners = []
    online_tests = {P, S, Y, M, N, D}
    mandatory = {(P, P5), (P, F5), (S, F5), (Y, F5), (M, S5)}
    alternatives = {(Y, P5), (D, S5)}
    missed_online, missed_offline = set(), set()
    for e, x, edges in hosts():
        code = encode(e, x)
        need(code not in seen, 'duplicate host')
        seen.add(code)
        choices = supports(edges)
        need(set(choices) <= seven, 'unrecognized shape')
        ps = succeeds(choices, (P, S), P5 | S5, True)
        need(ps == succeeds(choices, (P, S), P5 | S5, False), 'path/star discrepancy')
        any5 = succeeds(choices, (P, S), ALL, True)
        need(any5 == succeeds(choices, (P, S), ALL, False), 'order-5 discrepancy')
        on = succeeds(choices, seven, ALL, True)
        off = succeeds(choices, seven, ALL, False)
        need((on, off) == rules(e, x), 'table discrepancy')
        bad_first = frozenset(t for t in seven if ALL not in choices[t])
        bad_pair = frozenset((t, b) for t in seven for b in (P5, F5, S5)
                             if not any(m & b for m in choices[t]))
        missed_online.add(bad_first)
        missed_offline.add(bad_pair)
        need(on == bad_first.isdisjoint(online_tests), 'six online tests')
        for extra in alternatives:
            need(off == bad_pair.isdisjoint(mandatory | {extra}), 'six offline tests')
        if e == (1, 1, 1):
            need(on == (ps and x[-1] > 0), 'clique test')
        if on:
            online_keys.add(code)
        if off:
            offline_keys.add(code)
            winners.append((e, x, 'online' if on else 'offline only', code))
        values = dict(total=1, mixtures=ps, any5=any5, offline=off, online=on)
        rows[e].update(values)
        rows['all'].update(values)
        by_order[3 + sum(x)].update(values)
    # A host failing only one test forces that test. Another host
    # fails exactly two pair tests, forcing one of those alternatives.
    for t in online_tests:
        need(frozenset({t}) in missed_online, 'necessary online test')
    for t in mandatory:
        need(frozenset({t}) in missed_offline, 'necessary offline test')
    need(frozenset(alternatives) in missed_offline, 'necessary pair alternative')
    need(online_keys == ONLINE and offline_keys == OFFLINE, 'key list')
    need(len(seen) == 273 and rows['all']['mixtures'] == 105, 'host count')
    need(rows['all']['any5'] == 45, 'order-5 count')
    for name, table in [('AB,AC,BC', rows), ('Order', by_order)]:
        print(name, 'total   paths/stars   any5   offline   online')
        for group in (sorted(table) if name == 'Order' else sorted(table, key=str)):
            label = ''.join(map(str, group)) if isinstance(group, tuple) else group
            counts = table[group]
            print(label, *(int(counts[k]) for k in ('total', 'mixtures', 'any5', 'offline', 'online')))
    for e, x, label, code in sorted(winners):
        print(''.join(map(str, e)), ''.join(map(str, x)), label, code)
    print('PASS', len(seen), 'hosts,', len(offline_keys), 'offline,', len(online_keys), 'online')


if __name__ == '__main__':
    check()
