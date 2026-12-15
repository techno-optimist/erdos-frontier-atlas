"""Rebuild in temporary storage. Fail on any discrepancy and write no evidence."""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import json
from math import isqrt, prod
import subprocess

HERE = Path(__file__).resolve().parent


def require(test, message):
    if not test:
        raise ValueError(message)


def program(folder, stem):
    out = Path(folder) / stem
    subprocess.run(['c++', '-O3', '-std=c++17', str(HERE / (stem+'.cpp')), '-o', str(out)],
                   check=True, timeout=120)
    return str(out)


def run(exe, *args):
    return subprocess.run([exe,*args], check=True, capture_output=True, timeout=900,
                          text=True).stdout


def check_anchors(actual, report):
    require(actual == (HERE / 'anchors.txt').read_text(), 'anchor transcript mismatch')
    witnesses = {}
    for line in actual.splitlines():
        if line.startswith('hit '):
            fields = line.split()
            require(fields[2]=='k', 'malformed hit')
            key = fields[1]
            values = list(map(int, fields[3:]))
            require(witnesses.setdefault(key,values)==values,'same target, distinct preimages')
    expected = {report[key]['n']:report[key]['inputs'] for key in ['witness_6','witness_7']}
    require(witnesses==expected and len(witnesses)==2,'cross-check failed')


UPPER8 = 177556248389044339284600895827534151680


def eighth_target():
    """Direct inversion of the upper witness. No assumptions on primes of the input."""
    fs = {2:45,3:5,5:1,7:2,11:3,13:1,19:1,31:1,61:1,127:1,8191:1,131071:1}
    require(all(all(p % d for d in range(2,isqrt(p)+1)) for p in fs), 'bad prime')
    require(prod(p**e for p,e in fs.items())==UPPER8, 'bad upper target')
    items = list(fs.items())
    def visit(i, m):
        if i==len(items):
            return int(m==1)
        p,e = items[i]
        count = 0
        for j in range(e+1):
            power = p**j
            h = power*((power*p-1)//(p-1))
            if m%h==0:
                count += visit(i+1,m//h)
        return count
    require(visit(0,UPPER8)==8,'wrong number of preimages')


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument('--full', action='store_true')
    full = cli.parse_args().full
    eighth_target()
    expected = json.loads((HERE / 'receipt.json').read_text())
    with TemporaryDirectory(prefix='atlas-1060-') as tmp:
        one = program(tmp, 'minimum')
        damaged = subprocess.run([one,'--planted-failure'],text=True,capture_output=True,timeout=60)
        require(damaged.returncode==1 and 'independent divisor tests' in damaged.stderr,
                'damaged preimage was not rejected as intended')
        print('Rejected altered preimage.')
        got = json.loads(run(one, '--full' if full else '--quick'))
        if not full:
            del expected['full']
            expected['mode'] = 'quick'
        require(got==expected and got['status']=='PASS','prime recursion receipt mismatch')
        if full:
            two = program(tmp, 'anchors')
            result = run(two)
            check_anchors(result, got)
            try:
                check_anchors(result.replace('42330624000','42330624001'),got)
            except ValueError:
                print('Rejected damaged second transcript.')
            else:
                raise ValueError('failed damage test')
    print(json.dumps(dict(node='P1060', witnesses_checked=True, minima_recomputed=full, upper8=str(UPPER8),
                          six=got['witness_6']['n'],seven=got['witness_7']['n']),
                     separators=(',',':'),sort_keys=True))


if __name__ == '__main__':
    main()
