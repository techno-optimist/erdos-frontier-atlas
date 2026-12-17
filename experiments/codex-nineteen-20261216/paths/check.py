"""Construct the choices and verify each actual partition without a solver."""
import argparse
from itertools import combinations
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from paths import after, bits, strategy

LABELS = '0123456789ABCDEFGHI'
HOST = frozenset((i, j) for i, j in combinations(range(19), 2) if i + j < 19)


def need(test, message):
    if not test:
        raise ValueError(message)


def edge(i, j):
    return (i, j) if i < j else (j, i)


def neighbors(edges):
    g = {}
    for x, y in edges:
        need(x != y, 'loop')
        g.setdefault(x, set()).add(y)
        g.setdefault(y, set()).add(x)
    return g


def tree(edges, order):
    g = neighbors(edges)
    need(len(edges) == order - 1 and len(g) == order, 'wrong size')
    seen = set()
    queue = [next(iter(g))]
    while queue:
        x = queue.pop()
        if x not in seen:
            seen.add(x)
            queue.extend(g[x])
    need(len(seen) == order, 'disconnected')
    return g


def shape(edges, k):
    g = tree(edges, k)

    def root(x, parent):
        return '(' + ''.join(sorted(root(v, x) for v in g[x] if v != parent)) + ')'

    return min(root(x, None) for x in g)


def parse(word, k):
    need(len(word) == 19 and word.count('-') == 19 - k, 'bad word')
    pairs = set()
    roots = 0
    for x, ch in enumerate(word):
        if ch == '-':
            continue
        y = LABELS.index(ch)
        need(word[y] != '-', 'absent parent')
        if x == y:
            roots += 1
        else:
            pairs.add(edge(x, y))
    need(roots == 1 and pairs <= HOST, 'wrong root or nonedge')
    tree(pairs, k)
    return pairs


def split(edges):
    """Return high vertices in increasing degree and independent neighborhoods."""
    g = neighbors(edges)
    need(len(edges) == 56, 'wrong remainder')
    high = sorted((x for x in g if len(g[x]) >= 8), key=lambda x: len(g[x]))
    need([len(g[x]) for x in high] == list(range(8, 15)), 'degree list')
    need(all(edge(x, y) in edges for x, y in combinations(high, 2)), 'not a clique')
    need(all(x in high or y in high for x, y in edges), 'low edge')
    low = sorted(g.keys() - set(high))
    rows = tuple(sum(1 << i for i, v in enumerate(low) if v in g[x]) for x in high)
    return high, low, rows


def check_block(remaining, chosen, k, path):
    need(chosen <= remaining, 'edge repeated or unavailable')
    g = tree(chosen, k)
    maximum = max(map(len, g.values()))
    need(maximum == (2 if path else k - 1), 'shape')
    return remaining - chosen


def check_all(remaining, high, low, rows):
    """Branch over both requests before seeing which requests follow."""
    m = len(high)
    need(m == len(rows), 'height')
    if not m:
        need(not remaining, 'unassigned edge')
        return 1
    k = 2 * m + 1
    pick = strategy(rows)
    need(pick is not None, 'no path strategy')
    path = {edge(x, low[v.bit_length() - 1]) for x, q in zip(high, pick) for v in bits(q)}
    rest = check_block(remaining, path, k, True)
    count = check_all(rest, high[1:], [high[0]] + low, after(rows, pick))
    if m > 1:
        star = {e for e in remaining if high[-1] in e}
        rest = check_block(remaining, star, k, False)
        count += check_all(rest, high[:-1], low, rows[:-1])
    return count


def check_rows(lines):
    rows, cols, seen = {}, {}, set()
    count = 0
    for line in lines:
        i, j, red, blue = line.split()
        i, j = int(i), int(j)
        need((i, j) not in seen, 'duplicate pair')
        seen.add((i, j))
        a, b = parse(red, 19), parse(blue, 17)
        need(not a & b, 'top trees overlap')
        for d, label, edges, k in [(rows, i, a, 19), (cols, j, b, 17)]:
            word = shape(edges, k)
            need(d.setdefault(label, word) == word, 'tree changed')
        left = HOST - a - b
        count += check_all(left, *split(left))
    for d in (rows, cols):
        need(len(d) == len(set(d.values())) == 10, 'wrong number of distinct shapes')
    need(len(seen) == 100 and count == 6400, 'grid size')
    return count


def controls(lines):
    for run in (
        lambda: parse('0' * 18, 19),
        lambda: parse('1' + '0' * 18, 19),
        lambda: check_rows([lines[0], lines[0]]),
        lambda: check_block(HOST, {(0, 1), (0, 2), (0, 3)}, 4, True),
        lambda: check_block(HOST, {(0, 1), (17, 18)}, 3, True),
    ):
        try:
            run()
        except ValueError:
            continue
        raise AssertionError('accepted damaged input')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', type=Path, nargs='?', default=HERE / 'starts.txt')
    lines = parser.parse_args().file.read_text().splitlines()
    controls(lines)
    total = check_rows(lines)
    print(f'PASS 10 by 10 distinct pairs, {total} complete partitions and five controls')
