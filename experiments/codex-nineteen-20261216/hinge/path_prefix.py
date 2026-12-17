"""Check the displayed path and optionally tabulate prefixes in an expanded WEAVE1 file."""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
import hashlib
import runpy
import subprocess
import sys

EXAMPLE = (63486, 16381, 8187, 4087, 4047, 975, 447, 127, 127, 63, 31, 30, 7, 3, 1, 1)
PATH = (14, 0, 13, 1, 12, 2, 11, 3, 10, 4, 9, 5, 7, 6, 8)


def need(ok, what):
    if not ok:
        raise ValueError(what)


def edges(g):
    result = set()
    for i, row in enumerate(g):
        need(0 <= row < 1 << len(g) and not row >> i & 1, 'bad row')
        for j in range(i):
            need((row >> j & 1) == (g[j] >> i & 1), 'asymmetric edge')
            if row >> j & 1:
                result.add((j, i))
    return result


def check_stars(graph, r):
    remaining = set(graph)
    for i in range(r):
        star = {e for e in remaining if i in e}
        need(len(star) == 2 * (r - i), 'wrong star size')
        remaining.difference_update(star)
    need(not remaining, 'extra edges')


def holes(g, k):
    return sum(1 for i in range(k) for j in range(i) if not g[i] >> j & 1)


def example():
    graph = edges(EXAMPLE)
    check_stars(graph, 7)
    need(len(PATH) == len(set(PATH)) == 15, 'wrong path size')
    used = {tuple(sorted(e)) for e in zip(PATH, PATH[1:])}
    need(used <= graph, 'missing path edge')
    check_stars(graph - used, 6)
    need(holes(EXAMPLE, 6) == 1 and (4, 5) not in graph, 'unexpected prefix')
    print('Example verified, 15-path then stars with 12, 10, 8, 6, 4, 2 edges')


def pair(a, b):
    x, y = int(a), int(b)
    need(0 <= x < 317955 and 0 <= y < 48629, 'tree ID outside catalogue')
    need((a, b) == (str(x).encode(), str(y).encode()), 'noncanonical tree ID')
    return x, y


def summarize(data):
    # This only measures the labelled destinations. The proof checker
    # separately validates the maps, lower injections and union coverage.
    rows = data.splitlines()
    need(rows[0] == b'WEAVE1', 'expected an expanded supplement')
    at = rows.index(b'DATA')
    hosts = [tuple(map(int, row.split(b' :')[0].split()[2:]))
             for row in rows[at+1:] if row.startswith(b'15 ')]
    uses = defaultdict(set)
    placements = defaultdict(list)
    for row in rows[1:at]:
        if row.startswith(b'M '):
            _, a, b, idx, maps = row.split()
            i = int(idx)
            need(0 <= i < len(hosts)-1, 'bad destination index')
            g = hosts[i]
            key = pair(a, b)
            need(key not in uses[g], 'repeated graph for the same pair')
            uses[g].add(key)
            placements[key].append((g, maps))
    need(uses, 'no placements')
    for g in uses:
        need(15 <= len(g) <= 17, 'wrong destination width')
        check_stars(edges(g), 7)
    pairs = set().union(*uses.values())
    print('WEAVE1 SHA-256', hashlib.sha256(data).hexdigest())
    print('Pairs', len(pairs), 'graphs', len(uses), 'placements', sum(map(len, uses.values())))
    print('Example occurrences', len(uses.get(EXAMPLE, ())))
    print('Missing edges at k = 7', sorted(Counter(holes(g, 7) for g in uses).items()))
    print('k   graphs   placements   pairs with every placement counted')
    for k in range(7, 1, -1):
        surviving = set()
        graphs = count = 0
        for g, labels in uses.items():
            if holes(g, k):
                graphs += 1
                count += len(labels)
            else:
                surviving.update(labels)
        excluded = pairs - surviving
        print(f'{k} {graphs:8d} {count:12d} {len(excluded):8d}')
        if 0 < len(excluded) <= 5:
            print('   ', sorted(excluded))
    return placements


def play(placements, runner, source, tail=None, trace=None):
    """Use the first placement of each pair and check every path/star branch."""
    check = runpy.run_path(str(source / 'check.py'))
    generate = runpy.run_path(str(source / 'paths.py'))['paths']
    check_block, edge, bits = check['check_block'], check['edge'], check['bits']

    bottom = tail.get("size", 3) if tail else 0
    visited = Counter()
    @lru_cache(maxsize=8192)
    def plan(rows, inner):
        # Centre rows run from the smallest star to the largest.
        if tail and len(rows) == bottom:
            code = tail['key'](rows, inner)
            return code if code in tail['ONLINE'] else None
        if not rows:
            return ()
        mask = (1 << (len(rows) - 1)) - 1
        star = plan(rows[:-1], tuple(b & mask for b in inner[:-1]))
        if star is None:
            return None
        # A path demotes the first centre. On the low side its new
        # bit is 1 only in the neighbourhoods it actually meets.
        next_inner = tuple(b >> 1 for b in inner[1:])
        for chosen in generate(rows, lexical=bool(tail and tail.get('lexical'))):
            remainder = tuple(((r ^ p) << 1) | (b & 1)
                              for r, p, b in zip(rows[1:], chosen[1:], inner[1:]))
            follow = plan(remainder, next_inner)
            if follow is not None:
                return chosen, star, follow
        return None

    def verify(remaining, centres, low, tree):
        if tail and len(centres) == 6 and "observe" in tail:
            tail["observe"](remaining, centres[::-1], low)
        if tail and len(centres) == bottom:
            # Reconstruct the type directly from the actual edges. In
            # descending star order, a vertex with its own later neighbors
            # accounts for an entire star. The check also bounds the packed
            # multiplicities and excludes all edges outside this description.
            abc = centres[::-1]
            need(len(remaining) == bottom*(bottom+1), 'wrong tail size')
            for i, x in enumerate(abc):
                n = sum(edge(x, y) in remaining for y in abc[i+1:] + low)
                need(n == 2*(bottom-i), 'bad star order')
            from itertools import combinations
            code = sum(1 << i for i, e in enumerate(combinations(abc, 2))
                       if edge(*e) in remaining)
            for y in low:
                mask = sum(1 << i for i, x in enumerate(abc) if edge(x, y) in remaining)
                if mask:
                    code += 1 << (bottom*(bottom-1)//2 + bottom*(mask-1))
            need(code == tree and code in tail['ONLINE'], 'unverified continuation')
            visited[code] += 1
            return 1
        if not centres:
            need(not tree and not remaining, 'unassigned edges')
            return 1
        chosen, star, follow = tree
        order = 2 * len(centres) + 1
        path = {edge(x, low[b.bit_length() - 1])
                for x, q in zip(centres, chosen) for b in bits(q)}
        rest = check_block(remaining, path, order, True)
        total = verify(rest, centres[1:], [centres[0]] + low, follow)
        if len(centres) > 1:
            spokes = {e for e in remaining if centres[-1] in e}
            if trace is not None:
                trace[frozenset(remaining)] = (path, spokes)
            rest = check_block(remaining, spokes, order, False)
            total += verify(rest, centres[:-1], low, star)
        return total

    request = ''.join(f'{a} {b}\n' for a, b in placements).encode('ascii')
    response = subprocess.check_output([runner, '--trees', '/dev/stdin'], input=request)
    refs = response.splitlines()
    need(len(refs) == len(placements), 'reference count')
    count = 0
    for key, row in zip(placements, refs):
        adj = tuple(map(int, row.split()))
        need(len(adj) == 38, 'bad reference')
        centres = list(range(6, -1, -1))
        g, maps = placements[key][0]
        rows = tuple(g[i] >> 7 for i in centres)
        inner = tuple(sum(1 << (6-j) for j in centres if g[i] >> j & 1) for i in centres)
        tree = plan(rows, inner)
        need(tree is not None, f'no strategy on the first placement of {key}')
        need(len(maps) == 57, 'bad upper map length')
        remaining = set(check['HOST'])
        for i, h in enumerate((g, adj[:19], adj[19:])):
            image = [x - 65 for x in maps[19*i:19*(i+1)]]
            need(sorted(image) == list(range(19)), 'bad upper permutation')
            block = {edge(image.index(x), image.index(y)) for x, y in edges(h)}
            need(block <= remaining, 'bad upper partition')
            remaining -= block
        need(not remaining, 'incomplete upper partition')
        branches = verify(edges(g), centres, list(range(7, len(g))), tree)
        need(branches == (1 << (7-bottom) if tail else 64), 'wrong branch count')
        count += branches
        if tail and count % (2000 << (7-bottom)) == 0:
            print('Verified', count >> (7-bottom), 'placements', flush=True)
    if tail:
        need(sum(visited.values()) == count, 'bad tail count')
        print('Online PASS', len(placements), 'placements', count, 'prefixes', len(visited), 'tail types')
    else:
        print('Online PASS', len(placements), 'first placements', count, 'partitions')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mixed', action='store_true', help='also read an expanded supplement on stdin')
    parser.add_argument('--runner', type=Path, help='also check online play using the weave_stream reader')
    args = parser.parse_args()
    if args.runner and not args.mixed:
        parser.error('--runner needs --mixed')
    example()
    if args.mixed:
        choices = summarize(sys.stdin.buffer.read())
        if args.runner:
            play(choices, args.runner.resolve(), Path(__file__).resolve().parent.parent / 'paths')
