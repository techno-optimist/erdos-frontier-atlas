"""Replay archived research checks using the Python standard library and local compilers."""
import argparse
import hashlib
import subprocess
from pathlib import Path
import sys
import tempfile
import zipfile
from time import monotonic

HERE = Path(__file__).resolve().parent
CHECKOUT = HERE.name == 'reader' and (HERE.parent/'certificates').is_dir()
BASE = HERE.parent if CHECKOUT else HERE
DIRS = {p.name.split('-')[1]: p for p in (BASE/'experiments').glob('codex-*-20261214') if '-699-' not in p.name}
for topic, stem in [('699', 'surfaces'), ('cubic', 'cubic'), ('norms', 'norms'), ('det', 'determinants')]:
    DIRS[topic] = BASE/'experiments'/('codex-699-'+stem+'-20261214')
for topic, stem in [('104', '104-ten'), ('minima', '1060-minima'), ('962', '962-plateau'), ('prior552', '552-f39')]:
    DIRS[topic] = BASE/'certificates'/('erdos-'+stem)
DIRS['sokal'] = DIRS['906']/'sokal'
RUNS = {
    'quick': [('104', 'verify.py --quick'), ('276', 'escape.py'), ('502', 'check8.py'),
              ('699', 'verify.py'), ('1060', 'tiltcheck.py'), ('sokal', 'review/airy_alt.py')],
    '104': [('104', 'verify.py'), ('104', 'classification/classify.py')],
    'eleven': [('104', 'eleven/verify11.py')],
    '276': [('276', 'replay.py --full')],
    '502': [('502', name+'.py') for name in ('verify', 'check8', 'check_pyramids', 'parity/check_parity', 'parity/verify', 'packing/patterns', 'packing/layers')],
    'adjacent': [('sokal','extension/adjacent/replay.py')],
    'sokal': [('sokal', 'verify.py')]+[('sokal', 'review/'+n+'_alt.py') for n in ('airy','signs','schur')],
    '699': [('norms','controls.py'), ('det','detcheck/check.py'), ('699','verify.py')]+[
        ('699', 'listing/'+n+'.py') for n in ('verify','binary','taylor','strip','quotient','unified','shape','wider','polar','forms','batch')
    ]+[('699','listing/wider.py --mean'), ('699','listing/prism.cpp'),
       ('699','listing/prism.cpp -DMEAN_STRIP'), ('699','listing/prism.cpp -DLOW_STRIP')],
    'angles': [('699','listing/alternate.cpp'+opt) for opt in ('',' -DMEAN_STRIP',' -DLOW_STRIP')],
    'cubic': [('cubic','check.py'),('cubic','sieve_controls.py'),('det','third.py')],
    '1100': [('1100', 'replay.py')],
    '1060': [('1060', n+'.py') for n in ('verify','forest','reverse1060','tilt1060','tiltcheck','mersenne/staircase','mersenne/cliques','mersenne/packets','mersenne/check','mersenne/seeds')],
    '1041': [('1041', 'replay.py')],
    '509': [('509', 'replay.py')],
    '906': [('906', n+'.py') for n in ('checks','probe','positions','profiles','dimensions','profile_alt','rows','patch','effective','periods')],
    '243': [('243', 'verify.py')],
    '153': [('153', n+'.py') for n in ('gaps','audit','presscheck')],
    '552': [('552', 'check.py'), ('prior552', 'verify.py')],
    '835': [('835', 'thirds.py'), ('835','partial.py')],
    'minima': [('minima', 'verify.py --full')],
    '962': [('962', 'verify.py')],
}


def check_files():
    paths = set()
    if CHECKOUT:
        with zipfile.ZipFile(HERE/'downloads/Atlas-source.zip') as z:
            manifest = z.read('Atlas-source/SHA256SUMS').decode('utf8')
    else:
        manifest = (BASE/'SHA256SUMS').read_text('utf8')
    for row in manifest.splitlines():
        digest, name = row.split('  ', 1)
        if CHECKOUT and name in ('README.md', 'HISTORY.txt'):
            continue  # Archive-only front matter
        file = HERE/name if CHECKOUT and name == 'REPLAY.py' else BASE/name
        if name in paths or hashlib.sha256(file.read_bytes()).hexdigest() != digest:
            raise ArithmeticError('Duplicate or altered file '+name)
        paths.add(name)
    if not paths:
        raise ArithmeticError('Empty manifest')
    print('Matched', len(paths), 'files against SHA256SUMS.', flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('topics', nargs='*', help='One or more of '+', '.join(RUNS)+' (default: quick)')
    ap.add_argument('--hashes', action='store_true', help='Only compare file digests')
    args = ap.parse_args()
    check_files()
    if args.hashes:
        return
    started = monotonic()
    for topic in args.topics or ['quick']:
        if topic not in RUNS:
            ap.error('unknown topic '+topic)
        first = monotonic()
        for section, command in RUNS[topic]:
            folder = DIRS[section]
            file, *opts = command.split()
            work = (folder/file).parent
            print('\nChecking', str(folder.relative_to(BASE)/command), flush=True)
            if file.endswith('.cpp'):
                with tempfile.TemporaryDirectory() as tmp:
                    exe = str(Path(tmp)/'check')
                    subprocess.run(['c++','-std=c++17','-O3',*opts,Path(file).name,'-o',exe],cwd=work,check=True)
                    subprocess.run([exe], cwd=work, check=True)
            else:
                subprocess.run([sys.executable, '-IB', Path(file).name, *opts], cwd=work, check=True)
        print('PASS',topic,round(monotonic()-first,1),'s',flush=True)
    print('Requested checks passed in', round(monotonic()-started,1), 's.')


if __name__ == '__main__':
    main()
