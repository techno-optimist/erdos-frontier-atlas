"""Check the 44-key facts and pair witnesses in TAIL15.md."""
from collections import Counter
from itertools import combinations
from pathlib import Path


def need(ok, message):
    if not ok:
        raise ValueError(message)


def read_bank():
    rows = Path(__file__).with_name('keys13.txt').read_text().split()
    need(rows == sorted(set(rows)) and len(rows) == 44, 'order-13 keys')
    bank = set()
    for key in rows:
        need(len(key) == 67 and key.startswith('7fff'), 'six-center clique')
        low = tuple(m for m, x in enumerate(key[4:], 1) for _ in range(int(x, 16)))
        need(len(low) in (9, 10) and low.count(63) == 1, 'low support')
        need([sum(m >> i & 1 for m in low) for i in range(6)] == [7, 6, 5, 4, 3, 2],
             'center degrees')
        bank.add(low)
    need(len(bank) == 44, 'duplicate low list')
    return bank


def transformations(bank):
    # The surviving neighbors of z have mask 63,62,60,56,48,32 in order.
    possible = set().union(*bank) & {63, 62, 60, 56, 48, 32}
    need(possible == {63}, 'mask of z')
    matches = set()
    for old in bank:
        # L has mask 63. Append a zero to allow w to be private to A.
        other = old[:-1] + (0,)
        for i, w in enumerate(other):
            moved = [(m >> 1) + 32*(i == j) for j, m in enumerate(other)]
            new = tuple(sorted([31, 63] + [m for m in moved if m]))
            if new in bank:
                matches.add((old, w, new))
    need(matches == {(Q, 31, (1, 2, 3, 7, 13, 16, 31, 47, 63))}, 'transformation')
    print('Only transformation', next(iter(matches)))
    # Each of the four remaining choices leaves too many live lows after U.
    optional = [m for m in Q if not m & 1]
    need(optional == [2, 26], 'optional neighbors')
    for choice in range(4):
        private = 6 - bin(choice).count('1')
        surviving = 9 + private + 1 - 1 - 1 - 1 - int(not (choice & 1))
        need(surviving > 10, 'subdivision bound')


Q = (1, 2, 5, 7, 15, 26, 31, 33, 63)


def edge(u, v):
    need(u != v, 'loop')
    return tuple(sorted((u, v)))


def spokes(v, neighbors):
    return {edge(v, u) for u in neighbors}


def graph(centers, masks):
    out = {edge(u, v) for u, v in combinations(centers, 2)}
    for name, m in masks.items():
        out.update(edge(c, name) for i, c in enumerate(centers) if m >> i & 1)
    return out


def star(host, center):
    return {e for e in host if center in e}


def subdivision(v, middle, leaves):
    need(len(middle) == len(leaves) == 7 and len({v, *middle, *leaves}) == 15, 'U labels')
    return spokes(v, middle) | {edge(a, b) for a, b in zip(middle, leaves)}


def double(x, a, b, left, right):
    need(len(left) == len(right) == 6 and len({x, a, b, *left, *right}) == 15, 'D labels')
    return spokes(a, [x, *left]) | spokes(b, [x, *right])


def check_pair(bank, title, host, first, second):
    need(len(host) == 56, 'host size')
    for move in (first, second):
        need(len(move) == 14 and move <= host, 'opening subgraph')
        rest = host - move
        degree = Counter(v for e in rest for v in e)
        core = sorted((v for v in degree if degree[v] >= 7), key=degree.get, reverse=True)
        need([degree[v] for v in core] == [12, 11, 10, 9, 8, 7], 'suffix degrees')
        low = {v: sum(1 << i for i, c in enumerate(core) if edge(v, c) in rest)
               for v in degree if v not in core}
        need(graph(core, low) == rest and tuple(sorted(low.values())) in bank, 'suffix type')
    print('Both openings leave order-13 winners', title)


def examples(bank, emit=check_pair):
    low = {str(m): m for m in (127, 3, 7, 10, 15, 30, 33, 63, 85, 1)}
    h = graph('ABCDEFG', low)
    u = subdivision('127', 'ABCDEFG', ['1', '3', '15', '10', '63', '33', '85'])
    emit(bank, 'S U', h, star(h, 'A'), u)

    h = graph('BCDEFG', {str(m): m for m in Q})
    private = ['p', 'q', 'r', 's']
    h |= spokes('A', [*'BCDEFG', '63', '2', '26', '31', *private])
    d = double('63', 'A', 'B', ['2', '26', *private], ['1', '5', '7', '15', '31', '33'])
    emit(bank, 'S D', h, star(h, 'A'), d)

    low = {'1a': 1, '1b': 1, '3': 3, '6': 6, '15': 15, '19': 19, '28': 28, '47': 47, 'L': 63}
    middle, leaves = 'BFDLCE', ['1a', '1b', '3', '15', '19', '47']
    u = subdivision('x', 't' + middle, ['A', *leaves])
    h = graph('ABCDEF', low)
    need(h.isdisjoint(u), 'extra edges')
    d = double('t', 'x', 'A', middle, leaves)
    emit(bank, 'U D', h | u, u, d)


if __name__ == '__main__':
    data = read_bank()
    transformations(data)
    examples(data)
    print('PASS 44-key checks and three witnessed pairs of openings')
