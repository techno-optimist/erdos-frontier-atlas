"""Compile in a temporary directory, run each calculation and check both parity cases."""
from collections import Counter
from math import gcd, lcm
from pathlib import Path
import subprocess
import sys
import tempfile

BASE = Path(__file__).resolve().parent


def check_parity(data):
    counts = Counter()
    for line in data.splitlines():
        row = list(map(int, line.split()))
        ranks, residues = row[::2], row[1::2]
        period = lcm(*ranks)
        private = [[] for _ in ranks]
        for x in range(period):
            hits = [i for i, r in enumerate(ranks) if x % r == residues[i]]
            if len(hits) == 1:
                private[hits[0]].append(x)

        def limit(rank):
            if rank not in ranks:
                return 0
            t = private[ranks.index(rank)]
            return gcd(period, *(x-t[0] for x in t))
        parity = (residues[ranks.index(4)] - residues[ranks.index(24)]) % 2
        counts[parity, limit(4), limit(24), limit(48)] += 1
    if counts != {(0, 4, 24, 0): 30, (0, 4, 48, 48): 36}:
        raise ArithmeticError(counts)
    print('Parity and private ranks', counts, flush=True)


def run():
    if sys.argv[1:] not in ([], ['--full']):
        raise SystemExit('usage: python3 -IB replay.py [--full]')

    def script(name, *args):
        print('Checking', name, flush=True)
        subprocess.run([sys.executable, '-IB', str(BASE/(name+'.py')), *args], check=True)

    script('escape')
    script('levels')
    with tempfile.TemporaryDirectory() as tmp:
        pattern = Path(tmp)/'patterns.txt'
        for name in ('minimum', 'ceiling'):
            print('Checking', name, flush=True)
            exe = str(Path(tmp)/name)
            subprocess.run(['c++', '-std=c++17', '-O3', str(BASE/(name+'.cpp')), '-o', exe], check=True)
            subprocess.run([exe], check=True)
            if name == 'minimum':
                data = subprocess.check_output([exe, '--patterns'])
                check_parity(data)
                pattern.write_bytes(data)
        script('primefree')
        script('optimal')
        if len(sys.argv) == 2:
            for name in ('dual', 'primepairs', 'all17', 'moments'):
                script(name)
            script('rankcheck', str(BASE), str(pattern))
            script('slopes', str(pattern))
    print('All requested cover checks passed.')


if __name__ == '__main__':
    run()
