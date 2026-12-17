"""Replay online 11-tree moves from tail11.js as plain edge sets."""
import argparse
import json
import runpy
import subprocess
from collections import Counter
from itertools import combinations
from pathlib import Path


HERE = Path(__file__).resolve().parent


def need(condition, message):
    if not condition:
        raise ValueError(message)


def host(k):
    """Decode a 34-digit hexadecimal key to an edge set."""
    need(len(k) == 34 and all(c in '0123456789abcdef' for c in k), 'malformed key')
    flags = int(k[:3], 16)
    need(flags < 1024, 'too many flags')
    edges = {e for i, e in enumerate(combinations(range(5), 2)) if flags >> i & 1}
    v = 5
    for mask, count in enumerate(k[3:], 1):
        for _ in range(int(count, 16)):
            edges.update((u, v) for u in range(5) if mask >> u & 1)
            v += 1
    need([sum(x == i for x, y in edges) for i in range(5)] == [10, 8, 6, 4, 2],
         'peeling margins')
    return edges, v


def check(seven):
    table = runpy.run_path(str(seven))
    nine = runpy.run_path(str(HERE / 'tail9.py'))
    keys = (HERE / 'keys11.txt').read_text().split()
    need(len(keys) == 488 and keys == sorted(set(keys)), 'key count and order')
    bank = {k: nine['host'](int(k)) for k in (HERE / 'keys.txt').read_text().split()}
    need(len(bank) == 78, 'nine-key count')
    types = table['catalogue'](11)
    need(len(types) == 235, 'eleven-tree catalogue')
    results = Counter()
    proof = subprocess.check_output(['node', str(HERE / 'tail11.js'), '--proof'])
    for line in proof.splitlines():
        k, moves = json.loads(line)
        graph, n = host(k)
        seen = set()
        for code, image in moves:
            target = bank[code]
            need(len(image) == max(y for x, y in target)+1, 'map length')
            need(len(set(image)) == len(image) and
                 all(type(x) is int and 0 <= x < n for x in image), 'not an injection')
            suffix = {tuple(sorted((image[x], image[y]))) for x, y in target}
            need(len(suffix) == 20 and suffix <= graph, 'bad suffix')
            seen.add(table['shape'](graph - suffix))
        need(len(moves) == len(types) and seen == types, f'incomplete host {k}')
        results[k] += 1
    need(results == Counter(keys), 'host list')
    print('PASS', len(keys), 'hosts,', len(keys)*len(types), 'verified 11-tree moves')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--seven', type=Path, default=HERE / 'tail7.py')
    check(parser.parse_args().seven)
