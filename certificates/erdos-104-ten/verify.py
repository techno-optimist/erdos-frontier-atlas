#!/usr/bin/env python3
"""Verify a(10)=25 for the rich unit-circle sequence A003829."""
import argparse
from collections import Counter
import gzip
import hashlib
from itertools import combinations, product
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
import pathlib as _pathlib
HERE = _pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from exact import branches, safe_rows
from sectors import Sectors, need
import lower
import ptolemy
import affine
CENSUS = 'b05660e36dd9ec5e1b68d7bb8275ddb8cd7b502ccee9126bf985df67111844a2'
ORDERS = '2da0ac20c703ad3300b5ccc2bf0f729892386d77b528e58aab2dc4f239db5c3e'
LAST = 1249


def digest(data):
    return hashlib.sha256(data).hexdigest()


def patterns():
    def alternating(t):
        a,b,c = t
        return a != b and b != c
    good = []
    for rest in product('+-', repeat=5):
        s = '+'+''.join(rest)
        if sum(a != b for a,b in zip(s,s[1:])) < 2:
            continue
        for I in combinations(range(6),3):
            if alternating(s[i] for i in I) != alternating(s[i] for i in range(6) if i not in I):
                break
        else:
            good.append(s)
    need(good == ['++--++','+--++-'], 'six signs')


def census(binary, dual, audit_binary):
    def run(args):
        task = subprocess.run([str(binary),'10','26','8']+args,
                              check=True, capture_output=True)
        need(digest(task.stdout)==CENSUS, 'unexpected census')
        return task.stdout
    records = run([])
    if dual:
        need(run(['--pairs']) == records, 'generators disagree')
    if audit_binary is not None:
        second = subprocess.run([str(audit_binary),'10','26','0','--pairs'],
                                check=True, capture_output=True)
        need(second.stdout == records, 'audit filters disagree')
        print('All generated decisions also checked by separate matrix reduction',flush=True)
    items = [json.loads(row) for row in records.splitlines()]
    need(Counter(map(len,items)) == {26:1264, 27:2}, 'wrong census totals')
    for T in items:
        need(len(set(map(tuple,T)))==len(T) and all(0<=a<b<c<10 for a,b,c in T),
             'bad triple system')
        need(max(Counter(p for t in T for p in combinations(t,2)).values())<=2,
             'impossible pair count')
    print('Census from scratch', len(items), 'templates', flush=True)
    return items


def sweep(binary, frame, emit):
    _,W,D = frame
    rows = safe_rows(W,D)
    data = [f'{len(W)} {len(rows)}']+[' '.join(map(str,r)) for r in rows]
    task = subprocess.run([str(binary)]+(['--orders'] if emit else []),
                          input=('\n'.join(data)+'\n').encode(), check=True, stdout=subprocess.PIPE)
    lines = task.stdout.splitlines(keepends=True)
    status,starts,visits,leaves = lines.pop().decode().split()
    need(status in ('open','repeat','excluded'), 'unknown sweep result')
    need((status=='open') == (int(leaves)>0), 'inconsistent sweep')
    need(len(lines)==(int(leaves) if emit else 0), 'order output')
    if emit:
        need(digest(b''.join(lines))==ORDERS and all(l.startswith(b'O ') for l in lines),
             'unexpected order list')
    orders = [tuple(map(int,l.split()[1:])) for l in lines]
    return status, orders


def nine(binary, order):
    """Independent small-case benchmark, also excluding 22 through 24."""
    task = subprocess.run([str(binary),'9','21','8'],capture_output=True,check=True)
    systems = [json.loads(line) for line in task.stdout.splitlines()]
    counts = Counter()
    need(len(systems)==22 and all(len(T)==21 for T in systems), 'wrong nine-point census')
    for T in systems:
        states = {sweep(order,f,False)[0] for f in branches(T)}
        need('open' not in states, 'unresolved nine-point template')
        counts['linear' if not states else 'sweep' if 'excluded' in states else 'repeat'] += 1
    need(counts == dict(linear=13,sweep=3,repeat=6), 'wrong nine-point exclusions')
    need(sum(0 not in t for t in lower.TRIPLES)==20, 'wrong nine-point construction')
    print('Replicated a(9)=20',dict(counts),flush=True)


def reject(f, reason):
    try:
        f()
    except ValueError as e:
        need(str(e)==reason, 'wrong control rejection '+str(e))
    else:
        raise ValueError('accepted invalid proof for '+reason)


def controls(frame, orders):
    bad = list(lower.CENTRE)
    bad[4] = (0,0)
    reject(lambda: lower.check(seed=bad,verbose=False), 'contraction test failed')
    _,W,D = frame
    rows,blocked = ptolemy.close_pairs(W,D)
    with gzip.open(HERE/'multipliers.txt.gz','rt') as f:
        i,*c = map(int,next(f).split())
    reject(lambda: ptolemy.combine(rows,c[:-1]), 'wrong number of multipliers')
    z,h = ptolemy.combine(rows,[0]*len(c))
    reject(lambda: ptolemy.verify_arcs(z,h,blocked,orders[i]), 'no forced positive term')
    S = Sectors(W,blocked,orders[78])
    reject(lambda: S.replay(iter([[-1,0]])), 'no positive dependence at leaf')
    reject(lambda: ptolemy.check(frame,orders[:-1]), 'wrong number of angle orders')
    bad = json.loads((HERE/'affine.json').read_text())
    bad['cuts'][0][-1] += 100
    reject(lambda: affine.verify(orders[78],W,rows,blocked,bad),'AM-GM bound too strong')
    print('Six damaged controls rejected', flush=True)


def upper(tmp, quick, dual, audit):
    def build(name,flags=()):
        out = Path(tmp)/(name+("-audit" if flags else ""))
        subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',*flags,
                        str(HERE/(name+'.cpp')),'-o',str(out)], check=True)
        return out
    patterns()
    order = build('order')
    last = json.loads((HERE/'last.json').read_bytes())
    if quick:
        records = [(LAST,last)]
    else:
        extra = build('census',('-DCENSUS_DOUBLE_CHECK',)) if audit else None
        primary = build('census')
        nine(primary, order)
        cases = census(primary, dual, extra)
        need(cases[LAST]==last, 'wrong exceptional template')
        records = enumerate(cases)
    counts = Counter()
    pending = []
    for i,T in records:
        frames = list(branches(T))
        states = set()
        for frame in frames:
            status,orders = sweep(order,frame,i==LAST)
            states.add(status)
            if status=='open':
                pending.append((i,frame,orders))
        if not states:
            counts['linear'] += 1
        elif 'open' in states:
            counts['open'] += 1
        elif 'excluded' in states:
            counts['sweep'] += 1
        else:
            counts['repeat'] += 1
    need(len(pending)==1 and pending[0][0]==LAST, 'additional unresolved frame')
    if not quick:
        need(counts==dict(linear=1091,repeat=136,sweep=38,open=1), 'wrong exclusions')
        print('Exact eliminations and order search',dict(counts),flush=True)
    _,frame,orders = pending[0]
    ptolemy.check(frame,orders)
    controls(frame,orders)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--quick',action='store_true',help='only lower witnesses and the final template')
    mode.add_argument('--dual',action='store_true',help='repeat the full census by pair subsets as well')
    mode.add_argument('--audit',action='store_true',help='also cross-check every raw decision in the separate matrix implementation')
    mode.add_argument('--full',action='store_true',help='normal full verification (the default)')
    args = parser.parse_args()
    lower.check()
    subprocess.run([sys.executable,'-IB',str(HERE/'examples'/'compare25.py')],check=True)
    subprocess.run([sys.executable,'-IB',str(HERE/'examples'/'extend25.py')],check=True)
    with tempfile.TemporaryDirectory(prefix='circles10-') as tmp:
        upper(tmp,args.quick,args.dual,args.audit)
    result = {'lower_25':True, 'last_template_excluded':True,
              'upper_25':not args.quick, 'a10':None if args.quick else 25, 'erdos104_solved':False}
    print(json.dumps(result,separators=(',',':')))


if __name__ == '__main__':
    main()
