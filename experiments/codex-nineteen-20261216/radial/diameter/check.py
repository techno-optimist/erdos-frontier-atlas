"""Check the extension to diameter four with arbitrary center leaves."""
from collections import Counter
from itertools import product
from pathlib import Path
import argparse
import base64
import hashlib
import importlib.util
import lzma

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location('height', HERE.parent / 'check.py')
height = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(height)
upper = height.upper


def require(ok, message):
    if not ok:
        raise ValueError(message)


def catalogue(n):
    """Remove the center. Parts of size one are direct leaves."""
    def visit(left, limit, parts):
        if left == 0 and sum(m > 1 for m in parts) >= 2:
            yield (''.join(format(m-1, 'X') for m in parts),
                   upper.branches(*(m-1 for m in parts)))
        for m in range(min(left, limit), 0, -1):
            yield from visit(left-m, m, parts+[m])
    return dict(visit(n-1, n-1, []))


RED = catalogue(19)
BLUE = catalogue(17)


def chains():
    bits = {}
    for line in (HERE / 'chains.txt').read_text().splitlines():
        r, mask = line.split()
        require(r in RED and r not in bits and 0 <= int(mask) < 65536, 'wrong chain')
        bits[r] = int(mask)
    actual = set(height.strict(bits, RED))
    predicted = {r for r in RED if sum(int(x, 16) for x in r[1:]) < len(r)}
    require(len(actual) == 189 and actual == predicted, 'chain inventory')
    return actual


def placements():
    archive = (HERE / 'direct.xz.txt').read_bytes()
    data = lzma.decompress(base64.b64decode(b''.join(archive.split()), validate=True))
    require(hashlib.sha256(data).hexdigest() ==
            '133d98c152fd7d3aa0e238950f9f71831f000a51019d72bc5f82e687a48203c8', 'input')
    pairs = height.direct(data.decode('ascii').splitlines(), height.destinations(), RED, BLUE)
    require(len(pairs) == 28831, 'wrong placement count')
    return pairs


def account(narrow):
    require((len(RED), len(BLUE)) == (367, 215), 'wrong catalogues')
    require(len(set(RED.values())) == 367 and len(set(BLUE.values())) == 215,
            'repeated shape')
    require({r for r in RED if '0' not in r} == set(height.RED), '19 entries')
    require({b for b in BLUE if '0' not in b} == set(height.BLUE), '17 entries')
    strict = chains()
    direct = placements()
    result = {}
    for r, b in product(RED, BLUE):
        if r in strict:
            label = 'strict'
        elif len(r.rstrip('0')) == 2:
            label = 'three nonleaves'
        elif max(len(b), int(b[0], 16)+1) >= 13:
            label = 'high degree'
        elif b.rstrip('0') in ('22', '41', '42'):
            label = 'two branches'
        elif (r, b) in narrow and narrow[r, b] != 'open':
            label = 'smaller family'
        elif (r, b) in direct:
            label = 'direct'
        else:
            label = 'open'
        result[r, b] = label
    return result


BATCHES = {'extra': (179, 4061,
             '08a00569385a17b5b793908fe56f04f2438af8e12368579c1d66b032d0550b22')}


def adaptive():
    [(_, pairs)] = height.batches('extra', HERE, BATCHES, RED, BLUE, False)
    return pairs


def full():
    narrow = height.account()
    for name, pairs in height.batches(None):
        for pair in pairs:
            if narrow[pair] == 'open':
                narrow[pair] = name
    require('open' not in narrow.values(), 'height-two gap')
    result = account(narrow)
    require(Counter(result.values())['open'] == 179, 'remaining count')
    for pair in adaptive():
        require(result[pair] == 'open', 'unexpected adaptive pair')
        result[pair] = 'adaptive'
    require('open' not in result.values(), 'diameter-four gap')
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--extra', action='store_true', help='only the final 179 pairs')
    group.add_argument('--quick', action='store_true', help='skip adaptive batches')
    args = parser.parse_args()
    if args.extra:
        print('Verified final adaptive pairs', len(adaptive()))
        raise SystemExit
    result = account(height.account()) if args.quick else full()
    if args.quick:
        require(Counter(result.values())['open'] == 437, 'quick count')
    for name, count in Counter(result.values()).most_common():
        print(name, count)
    gaps = [pair for pair, name in result.items() if name == 'open']
    print('Diameter exactly four', len(result)-len(gaps), 'of', len(result))
