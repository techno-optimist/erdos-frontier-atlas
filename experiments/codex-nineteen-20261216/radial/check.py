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


def direct(lines, keys, red=RED, blue=BLUE):
    seen = set()
    for line in lines:
        r, b, first, second = line.split()
        require((r, b) not in seen, 'duplicate pair')
        g = half()
        upper.remove(g, first, 19, red[r])
        upper.remove(g, second, 17, blue[b])
        require(upper.key(g) in keys, 'wrong remainder')
        seen.add((r, b))
    return seen


# One chain per row. Each bit at i-1 requests the partial sum i.
CHAINS = {'111111111': 511, '31111111': 639, '5111111': 1087, '711111': 2079,
          '91111': 4111, 'B111': 8199, 'D11': 16387, 'F1': 32769}


def strict(chains=CHAINS, red=RED):
    for shape, bits in chains.items():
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
        upper.remove(g, word, 19, red[shape])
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
    'last': (7, 280, '2346d006109015e96b6ec6701f7c10ca0dde5066f19903ee85cb839700b03751'),
    'second': (147, 3499, '0729ac98d2909851f35344e6ac6e6ab49cc0b037b8bd35e857d55e9c97810401'),
    'first': (93, 824, '492a952e470f18bdb3511cfb9d1364a1c3126ca46a0aea85f12848037fb1a630'),
}


def read_batch(name, reader, exe, directory=HERE, inventory=BATCHES, red=RED, blue=BLUE):
    count, size, digest = inventory[name]
    targets = []
    for line in (directory / (name + '.txt')).read_text().splitlines():
        r, b, first, second = line.split()
        g = half()
        upper.remove(g, first, 19, red[r])
        upper.remove(g, second, 17, blue[b])
        targets.append(((r, b), upper.key(g)))
    required = {p for p, _ in targets}
    require(len(required) == count and len(targets) == size, 'batch dimensions')
    parity = upper.PARITY
    unpack = [sys.executable, '-IB', BANK.parent / 'archive.py',
              'unpack', directory / (name + '.xz.txt')]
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


def radial_code(graph, n):
    """Read the leaf counts from the actual catalogue entry."""
    require(len(graph) == 19 and not any(graph[n:]), 'catalogue padding')
    deg = [bin(x).count('1') for x in graph[:n]]
    internal = {v for v, d in enumerate(deg) if d >= 2}
    centers = [v for v in internal if graph[v] == sum(1 << j for j in internal-{v})]
    require(len(centers) == 1, 'wrong internal tree')
    shape = sorted((deg[v]-1 for v in internal-{centers[0]}), reverse=True)
    require(len(shape) >= 2 and sum(shape)+len(shape)+1 == n, 'wrong branches')
    return ''.join(format(v, 'X') for v in shape)


def hinge_batch(tmp, compiler):
    """Replay the supplement and translate exactly the accepted pairs."""
    folder = HERE.parent / 'hinge'
    exe = tmp / 'weave'
    subprocess.run([*compiler, '-std=c++17', '-O3', '-I', upper.PARITY,
                    folder / 'weave_stream.cpp', '-o', exe], check=True)
    result = subprocess.check_output([sys.executable, '-IB', folder / 'check_bundle.py',
                                      exe, upper.PARITY, BANK.parent, folder / 'hinge.xz.txt'])
    lines = [row for row in result.splitlines() if row and row[0:1].isdigit()]
    require(len(lines) == 15, 'wrong hinge count')
    path = tmp / 'accepted'
    path.write_bytes(b'\n'.join(lines)+b'\n')
    refs = subprocess.check_output([exe, '--trees', path]).splitlines()
    pairs = set()
    for row in refs:
        masks = list(map(int, row.split()))
        pair = radial_code(masks[:19], 19), radial_code(masks[19:], 17)
        require(pair[0] in RED and pair[1] in BLUE, 'wrong pair')
        pairs.add(pair)
    require(len(pairs) == len(lines) == len(refs), 'lost a pair')
    return pairs


def batches(only, directory=HERE, inventory=BATCHES, red=RED, blue=BLUE, hinge=True):
    # Reuse the unmodified parity checks with compact storage of closed blocks.
    spec = importlib.util.spec_from_file_location('compact', HERE.parent / 'hinge' / 'verify_weave.py')
    compact = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(compact)
    reader = compact.load_module(upper.PARITY)
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / 'radial'
        compiler = shlex.split(os.environ.get('CXX', 'c++'))
        subprocess.run([*compiler, '-std=c++17', '-O3', '-I', upper.PARITY, upper.PRODUCER,
                        '-o', exe], check=True)
        for name in inventory:
            if only is None or name == only:
                yield name, read_batch(name, reader, exe, directory, inventory, red, blue)
                reader.Language.union.cache_clear()
        if hinge and (only is None or only == 'hinge'):
            yield 'hinge', hinge_batch(Path(tmp), compiler)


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
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--batch", choices=[*BATCHES, 'hinge'], help="only this batch beyond the quick checks")
    mode.add_argument("--quick", action="store_true", help="skip the adaptive batches here")
    args = parser.parse_args()
    result = account()
    if not args.quick:
        for name, pairs in batches(args.batch):
            for pair in pairs:
                if result[pair] == "open":
                    result[pair] = name
    expected = {None: 0, 'first': 166, 'second': 114, 'last': 251, 'hinge': 243}
    require(Counter(result.values())['open'] == (258 if args.quick else expected[args.batch]),
            'unexpected coverage')
    for name, count in Counter(result.values()).most_common():
        print(name, count)
    gaps = {pair for pair in result if result[pair] == 'open'}
    print('Covered', len(result)-len(gaps), 'of', len(result))
