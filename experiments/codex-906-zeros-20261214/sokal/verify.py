"""Replay the boundary certificates and finite connected-graph cross-checks.

All C++ files compile in a temporary directory. Use --core for just the
least-zero certificates and quick cross-checks.
"""
from math import comb, factorial, gcd
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent


def need(cond, why):
    if not cond:
        raise ArithmeticError(why)


def connected(limit):
    """The component containing vertex 1 gives a recurrence in q=1+v."""
    table = [None]
    for n in range(1, limit + 1):
        a = [0] * (comb(n, 2) + 1)
        a[-1] = 1
        for k in range(1, n):
            offset = comb(n-k, 2)
            for i, c in enumerate(table[k]):
                a[offset+i] -= comb(n-1, k-1)*c
        table.append(a)
        if n > 1:
            b = a.copy()
            for j in range(n-1):
                for i in range(1, len(b)):
                    b[i] += b[i-1]
                need(b.pop() == 0, 'bad multiplicity at q=1')
                b = [-x for x in b]
            yield n, b


def exterior(p):
    """Schur recursion on an integer polynomial in increasing degree."""
    while len(p) > 1:
        if abs(p[0]) <= abs(p[-1]):
            return False
        t = [p[0]*x - p[-1]*y for x, y in zip(p, reversed(p))][:-1]
        d = gcd(*t)
        p = [x//d for x in t]
    return p[0] != 0


def graph_checks():
    for n, p in connected(18):
        need(sum(p) == n**(n-2) and min(p) >= 0, 'tree count')
        e1 = e2 = 0
        for j in range(3, n+1):
            coeff = factorial(n)//factorial(n-j)*n**(n-j)
            #  first count times 2n, second count times 24n
            e1 += coeff
            if j >= 4:
                e2 += coeff*j*(6*comb(j-2, 2)-comb(j-3, 2))
        need(sum(i*x for i, x in enumerate(p))*2*n == e1, 'unicyclic')
        need(sum(comb(i, 2)*x for i, x in enumerate(p))*24*n == e2, 'bicyclic')
        need(exterior(p), 'Schur recursion')
    need(not exterior([1,1]) and not exterior([1,-3,1]) and
         not exterior([1,2]), 'Schur controls')
    print('Connected polynomials through 18, two moment identities, three controls passed.', flush=True)


def run_cpp(tmp, name, old, new, diagnostic):
    exe = tmp/'tiny'
    src = HERE/name
    changed = tmp/'mutated.cpp'
    original = src.read_text()
    need(original.count(old)==1, 'mutation missing or ambiguous')
    changed.write_text(original.replace(old,new))
    for f in (src,changed):
        subprocess.run(['c++','-std=c++17','-O3','-fno-fast-math','-ffp-contract=off',
                        str(f),'-o',str(exe)], check=True)
        result = subprocess.run([str(exe)], text=True, capture_output=True)
        if f == src:
            print(result.stdout, end='', flush=True)
            need(result.returncode==0 and result.stdout.endswith('PASS\n'), name)
        else:
            need(result.returncode==1 and 'interval failure' in result.stderr and
                 diagnostic in result.stdout, 'damaged certificate accepted')
            print('Planted failure rejected in',name,flush=True)


def program(path):
    subprocess.run([sys.executable,'-IB',str(HERE/path)], check=True)


def main():
    need(sys.argv[1:] in ([], ['--core']), 'usage: verify.py [--core]')
    graph_checks()
    program('segment.py')
    with tempfile.TemporaryDirectory() as dirname:
        tmp = Path(dirname)
        run_cpp(tmp,'arc.cpp','quad+R(.03125)','quad+R(1.e30)','fail h ')
        if len(sys.argv)==1:
            run_cpp(tmp,'derivative.cpp','1.6071327','1.55','')
            program('inverse.py')
            program('complete/angle.py')
            run_cpp(tmp,'complete/counts.cpp','quad+R(.03125)','quad+R(1.e30)','fail h ')
            program('complete/finite.py')
            program('airy_starts.py')
            run_cpp(tmp,'sign.cpp','err(1e-8)','err(1.0)','')
            program('crossing.py')
            program('review/bromwich.py')
            program('ratio/replay.py')
            program('extension/replay.py')
            program('extension/adjacent/replay.py')
            program('cumulants.py')
    print('All requested checks passed.', flush=True)


if __name__ == '__main__':
    main()
