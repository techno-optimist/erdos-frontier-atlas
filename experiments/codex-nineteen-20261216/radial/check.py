"""Account for a rectangular family of trees of diameter four."""
from collections import Counter
from itertools import product
from pathlib import Path
import argparse
import hashlib
import os
import shlex
import subprocess
import sys
import tempfile
import importlib.util


HERE = Path(__file__).resolve().parent
BANK = HERE.parent / 'destinations' / 'bank505.txt'
SHA = 'b82855d48084ec52ef9f78c86bd94669d80b69db62d533ca3d3795dc8900c899'
SPEC = importlib.util.spec_from_file_location('upper', HERE.parent / 'adaptive' / 'check.py')
upper = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(upper)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def catalogue(order):
    """Partition order-1 into parts at least two, a hub plus its leaves."""
    def visit(left, maximum, counts):
        if not left and len(counts) >= 2:
            yield (''.join(format(v, 'X') for v in counts), upper.branches(*counts))
        for size in range(min(left, maximum), 1, -1):
            yield from visit(left-size, size, counts+[size-1])
    return dict(visit(order-1, order-1, []))


RED, BLUE = catalogue(19), catalogue(17)


def half():
    return [sum(1 << y for y in range(19) if x != y and x+y < 19) for x in range(19)]


def destinations():
    data = BANK.read_bytes()
    require(hashlib.sha256(data).hexdigest() == SHA, 'unexpected bank')
    keys = {upper.key(list(map(int, line.split()))) for line in data.splitlines()}
    require(len(keys) == 505, 'destination count')
    return keys


def direct(lines, keys):
    seen = set()
    for line in lines:
        r, b, first, second = line.split()
        require((r, b) not in seen, 'duplicate pair')
        g = half()
        upper.remove(g, first, 19, RED[r])
        upper.remove(g, second, 17, BLUE[b])
        require(upper.key(g) in keys, 'wrong remainder')
        seen.add((r, b))
    return seen


# One chain per row. Each bit at i-1 requests the partial sum i.
CHAINS = {'111111111': 511, '31111111': 639, '5111111': 1087, '711111': 2079,
          '91111': 4111, 'B111': 8199, 'D11': 16387, 'F1': 32769}


def strict():
    for shape, bits in CHAINS.items():
        f = list(range(19))
        x = 0
        for i in range(1, 18):
            if i == 17 or bits & (1 << (i-1)):
                f[x] = i + int(i > 8)
                x = f[x]
        # The preimages of labels 1 through 17 must give exactly H17.
        require(sorted(f) == list(range(1, 19))+[18], 'not a copy and two isolates')
        g = half()
        residual = [sum(1 << j for j in range(19) if i != j and f[i]+f[j] < 19)
                    for i in range(19)]
        require(all((a & b) == b for a, b in zip(g, residual)), 'missing edge')
        parent = {0: 0}
        queue = [0]
        for i in queue:
            for j in range(19):
                if j not in parent and (g[i] ^ residual[i]) >> j & 1:
                    parent[j] = i
                    queue.append(j)
        word = ''.join(upper.ALPHABET[parent[i]] for i in range(19))
        upper.remove(g, word, 19, RED[shape])
        require(g == residual, 'wrong strict remainder')
        yield shape


def earlier():
    """Identify the twelve cases by their actual branches, ignoring indices."""
    red = {v: k for k, v in RED.items()}
    blue = {v: k for k, v in BLUE.items()}
    return {(red[upper.SHAPES[i]], blue[upper.SHAPES[j]]) for i, j in upper.REQUIRED}


MOVES = {('43222', '6411'): (3, 4), ('55111', '6222'): (2, 5),
         ('73111', '32222'): (4, 5)}


def switches(lines, keys):
    """Require every unordered proper split of both specified rows."""
    required = {(r, b, y, m) for (r, b), rows in MOVES.items() for y in rows
                for m in range(1, 1 << (y-1))}
    for line in lines:
        r, b, row, mask, first, second = line.split()
        y, m = int(row), int(mask)
        require(0 < m < (1 << y)-1, 'nontrivial split')
        case = (r, b, y, min(m, (1 << y)-1-m))
        require(case in required, 'duplicate or unexpected split')
        required.remove(case)
        g = half()
        for t in range(y):
            if m >> t & 1:
                z = 18-t
                require(g[0] >> z & 1 and not g[y] >> z & 1, 'bad switch')
                g[0] ^= 1 << z
                g[y] ^= 1 << z
                g[z] ^= 1 | (1 << y)
        upper.remove(g, first, 19, RED[r])
        upper.remove(g, second, 17, BLUE[b])
        require(upper.key(g) in keys, 'wrong switched remainder')
    require(not required, 'missing split')
    return set(MOVES)


BATCHES = {
    'first': (93, 824, '492a952e470f18bdb3511cfb9d1364a1c3126ca46a0aea85f12848037fb1a630'),
}


def read_batch(name, reader, exe):
    count, size, digest = BATCHES[name]
    targets = []
    for line in (HERE / (name + '.txt')).read_text().splitlines():
        r, b, first, second = line.split()
        g = half()
        upper.remove(g, first, 19, RED[r])
        upper.remove(g, second, 17, BLUE[b])
        targets.append(((r, b), upper.key(g)))
    required = {p for p, _ in targets}
    require(len(required) == count and len(targets) == size, 'batch dimensions')
    parity = upper.PARITY
    unpack = [sys.executable, '-IB', BANK.parent / 'archive.py',
              'unpack', HERE / (name + '.xz.txt')]
    producer = [exe, parity / 'hosts15.txt', parity / 'extra17.txt', '-']
    with subprocess.Popen(unpack, stdout=subprocess.PIPE, stderr=subprocess.PIPE) as src:
        with subprocess.Popen(producer, stdin=src.stdout, stdout=subprocess.PIPE) as proc:
            src.stdout.close()
            try:
                upper.read(reader, proc.stdout, targets, required=required)
            except BaseException:
                proc.kill()
                raise
            require(proc.wait() == 0, 'producer failed')
        log = src.stderr.read().decode()
        require(src.wait() == 0 and digest in log, 'unexpected input stream')
    return required


def batches():
    spec = importlib.util.spec_from_file_location('odd', upper.PARITY / 'stream.py')
    reader = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reader)
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / 'radial'
        compiler = shlex.split(os.environ.get('CXX', 'c++'))
        subprocess.run([*compiler, '-std=c++17', '-O3', '-I', upper.PARITY, upper.PRODUCER,
                        '-o', exe], check=True)
        for name in BATCHES:
            yield name, read_batch(name, reader, exe)


def account():
    require((len(RED), len(BLUE)) == (87, 54), 'catalogue')
    require(len(set(RED.values())) == 87 and len(set(BLUE.values())) == 54, 'repetition')
    direct_pairs = direct((HERE / 'direct.txt').read_text().splitlines(), destinations())
    require(len(direct_pairs) == 4317, 'direct pair count')
    rows = set(strict())
    previous = earlier()
    trades = switches((HERE / 'moves.txt').read_text().splitlines(), destinations())
    label = {}
    for r, b in product(RED, BLUE):
        if (r, b) in direct_pairs:
            reason = '505 destinations'
        elif r in rows:
            reason = 'strict removal'
        elif len(r) == 2:
            reason = 'three nonleaves'
        elif max(int(b[0], 16)+1, len(b)) >= 13:
            reason = 'high degree'
        elif r == 'A32':
            reason = 'three hubs'
        elif (r, b) in previous:
            reason = 'twelve families'
        elif (r, b) in trades:
            reason = 'two rows'
        else:
            reason = 'open'
        label[r, b] = reason
    return label


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true", help="skip the adaptive batches here")
    args = parser.parse_args()
    result = account()
    if not args.quick:
        for name, pairs in batches():
            for pair in pairs:
                if result[pair] == "open":
                    result[pair] = name
    for name, count in Counter(result.values()).most_common():
        print(name, count)
    gaps = {pair for pair in result if result[pair] == 'open'}
    print('Covered', len(result)-len(gaps), 'of', len(result))
