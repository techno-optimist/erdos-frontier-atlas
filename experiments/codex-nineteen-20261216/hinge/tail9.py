"""Check every positive 9-tree move using plain edge sets and tail7.py."""
import argparse
import json
import runpy
import subprocess
from itertools import combinations
from pathlib import Path


HERE = Path(__file__).resolve().parent


def need(condition, message):
    if not condition:
        raise ValueError(message)


def host(key):
    """Decode each 20-edge graph independently of the JavaScript classifier."""
    need(0 <= key < 2**64, 'key range')
    edges = {e for i, e in enumerate(combinations(range(4), 2)) if key >> i & 1}
    v = 4
    for mask in range(1, 16):
        multiplicity = (key >> (6 + 4*(mask-1))) & 15
        for _ in range(multiplicity):
            edges.update((u, v) for u in range(4) if mask >> u & 1)
            v += 1
    need([sum(x == i for x, y in edges) for i in range(4)] == [8, 6, 4, 2],
         'peeling margins')
    return edges


def peel7(edges):
    """Choose largest remaining degree repeatedly, then encode the incidence."""
    centers, rest = [], edges.copy()
    while rest:
        degree = {}
        for edge in rest:
            for v in edge:
                degree[v] = degree.get(v, 0) + 1
        target = 6 - 2*len(centers)
        candidates = [v for v, d in degree.items() if d >= target]
        need(len(candidates) == 1 and degree[candidates[0]] == target, 'peeling failed')
        c, = candidates
        centers.append(c)
        rest = {e for e in rest if c not in e}
    need(len(centers) == 3, 'suffix centers')
    key = sum(1 << i for i, e in enumerate(combinations(centers, 2))
              if tuple(sorted(e)) in edges)
    for v in {u for e in edges for u in e} - set(centers):
        m = sum(1 << i for i, c in enumerate(centers) if tuple(sorted((c, v))) in edges)
        key += 1 << (3*m)
    return key


def check(seven):
    table = runpy.run_path(str(seven))
    proof = json.loads(subprocess.check_output(['node', str(HERE / 'tail9.js'), '--proof']))
    need(set(proof['online7']) == table['ONLINE'], 'seven-key table')
    keys = list(map(int, (HERE / 'keys.txt').read_text().split()))
    need(len(keys) == 78 and keys == sorted(set(keys)), 'key count and order')
    need([int(k) for k, moves in proof['hosts']] == keys, 'nine-key table')
    types = table['catalogue'](9)
    need(len(types) == 47, 'nine-tree catalogue')
    for k, moves in proof['hosts']:
        graph = host(int(k))
        seen = set()
        for move in moves:
            need(len(move) == 6 and all(type(x) is int and x >= 0 for x in move),
                 'bad move')
            suffix = {tuple(sorted((v, u))) for v, row in zip(move[:3], move[3:])
                      for u in range(row.bit_length()) if row >> u & 1}
            need(len(suffix) == 12 and suffix <= graph, 'suffix edges')
            need(peel7(suffix) in table['ONLINE'], 'losing continuation')
            seen.add(table['shape'](graph - suffix))
        need(len(moves) == len(types) and seen == types, f'incomplete host {k}')
    print('PASS', len(keys), 'hosts,', len(keys) * len(types), 'verified 9-tree moves')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--seven', type=Path, default=HERE / 'tail7.py')
    check(parser.parse_args().seven)
