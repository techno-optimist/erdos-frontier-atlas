#!/usr/bin/env python3
"""Classify rich unit-circle incidence patterns for ten points at 25 circles."""
import argparse
from collections import Counter
import gzip
from hashlib import sha256
from itertools import combinations
import json
import os
import pathlib as _pathlib
from pathlib import Path
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = _pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path[:0] = [str(ROOT), str(ROOT/'examples')]
from exact import branches, impose, neg, partitions, prohibited, relations, safe_rows, signed
import ptolemy as log
from sectors import need
import verify25

DIGEST = 'b9935c02577061f9535405e8108566dbdc4438f6a144c7a49598e703a6dcd74a'
LAST = 428688 + 1249
OTHER = 387843
WITNESSES = {
    252420: ('witness25.json', (0,2,9,1,3,4,5,6,7,8)),
    252421: ('witness25-second.json', (0,3,1,5,2,9,6,8,7,4)),
}
# For the nine indicated records, images of the 20 signed unit labels
# of the exceptional 26-triple frame. Negative indices indicate negation.
TRANSFERS = {
    226680: (-1,-8,10,-9,-5,13,16,12,-6,11,15,-3,-4,-7,-2,-14,17,19,18,20),
    244086: (-11,-3,-4,2,9,5,-1,7,8,6,10,13,12,14,15,16,20,19,18,17),
    246906: (-15,-2,-4,-3,-12,8,5,9,-13,-14,-16,-7,-6,-10,-1,-11,20,19,18,17),
    298157: (15,-6,-11,12,4,8,-7,5,10,-1,16,-2,3,9,-14,-13,20,18,19,17),
    316763: (-15,-2,3,4,-13,8,5,10,-14,-12,-16,-7,-6,1,11,-9,17,18,20,19),
    347484: (15,-5,9,-8,3,-1,4,10,-12,7,16,6,-2,11,-14,-13,18,20,19,17),
    349576: (-15,8,-9,5,-2,-1,-4,12,-11,-7,-16,-6,3,10,14,13,17,19,20,18),
    358250: (15,12,14,13,4,7,3,2,1,6,5,-9,-11,-10,-8,-16,-19,-20,-17,-18),
    423663: tuple(range(1,21)),
}
# Symmetries of the signed unit-vector system for the other template.
MAPS = [
    tuple(range(1,20)),
    (2,3,1,10,7,12,-11,-6,-4,-9,-5,-8,-15,-13,14,16,17,18,19),
    (3,1,2,-9,-11,-8,5,-12,-10,4,-7,6,-14,15,-13,16,17,18,19),
    (-1,-3,-2,12,7,10,5,9,8,6,11,4,15,-14,13,19,18,17,16),
    (-2,-1,-3,-8,-11,-9,7,-4,-6,12,-5,10,14,13,-15,19,18,17,16),
    (-3,-2,-1,6,5,4,-11,-10,-12,-8,-7,-9,-13,-15,-14,19,18,17,16),
]


def packed_records(path):
    """Decode 15-byte incidence masks in the census triple order."""
    triples = [(i,j,k) for k in range(2,10) for j in range(1,k) for i in range(j)]
    with gzip.open(path,'rb') as stream:
        while True:
            line = stream.read(15)
            if not line:
                return
            need(len(line)==15,'incomplete incidence code')
            code = int.from_bytes(line,'little')
            T = []
            while code:
                t = code & -code
                T.append(triples[t.bit_length()-1])
                code -= t
            yield (json.dumps(T,separators=(',',':'))+'\n').encode()


def generate(binary):
    """Stream the full census without writing the uncompressed records."""
    with subprocess.Popen([binary,'10','25','8','--ties'],stdout=subprocess.PIPE) as job:
        yield from job.stdout
        need(job.wait()==0,'incidence generation failed')


def screen(binary, source, expected):
    digest = sha256()
    counts = Counter()
    # The executable emits only surviving records, in input order.
    with tempfile.TemporaryFile() as out:
        with subprocess.Popen([binary],stdin=subprocess.PIPE,stdout=out) as job:
            for i,line in enumerate(source):
                need(i<429954,'unexpected record')
                digest.update(line)
                counts[line.count(b'[')-1] += 1
                job.stdin.write(line)
            job.stdin.close()
            need(job.wait()==0,'screen did not finish')
        need(counts=={25:428688,26:1264,27:2},'wrong counts')
        need(digest.hexdigest()==DIGEST,'wrong incidence stream')
        out.seek(0)
        survivors = {}
        for line in out:
            k,status,text = line.split(maxsplit=2)
            i = int(k)
            need(status==b'order' and i not in survivors,'unfinished screen')
            survivors[i] = json.loads(text)
    need(survivors==expected,'different screen survivors')
    print('Full screen verified',dict(counts),flush=True)


def sweep(binary, frame, emit=False):
    _,W,D = frame
    rows = safe_rows(W,D)
    data = [f'{len(W)} {len(rows)}']+[' '.join(map(str,r)) for r in rows]
    result = subprocess.run([binary]+(['--orders'] if emit else []),
                            input='\n'.join(data)+'\n',text=True,
                            stdout=subprocess.PIPE,check=True)
    lines = result.stdout.splitlines()
    status,starts,nodes,leaves = lines.pop().split()
    if not emit:
        need(status in ('repeat','excluded') and int(leaves)==0 and not lines,
             'additional collision branch survives')
        return
    need(status=='open' and int(leaves)==len(lines)>0,'incomplete sweep')
    orders = []
    for line in lines:
        head,*trail = line.split()
        s = tuple(map(int,trail))
        need(head=='O' and sorted(map(abs,s))==list(range(1,len(W)+1)),'bad order')
        orders.append(s)
    return orders


def block_pairs(W,D):
    rows = relations(W,3)
    blocked = prohibited(W,D)
    while True:
        old = len(blocked)
        for row in rows:
            need(not any(map(sum,zip(*(signed(W,i) for i in row)))),'false relation')
            if not any(partitions(row,blocked)):
                for a,b in combinations(row,2):
                    blocked.update([(a,b),(b,a),(-a,-b),(-b,-a)])
        if len(blocked)==old:
            return rows,blocked


def images(W,V,f,required):
    """Check that the mapped rows of V satisfy every row relation of W."""
    need(len(f)==len(W) and sorted(map(abs,f))==list(range(1,len(V)+1)),'bad map')
    need(log.rank([w+signed(V,i) for w,i in zip(W,f)])==log.rank(W),
         'linear relations are not preserved')
    return {(log.mapped(f,i),log.mapped(f,j)) for i,j in required}


def transfer(binary, W, required, T, f):
    (X,V,D), = branches(T)
    _,blocked = block_pairs(V,D)
    needed = images(W,V,f,required)
    forced = []
    for i,j in sorted(needed):
        if (i,j) in blocked:
            continue
        # Suppose the missing inequality fails and impose u_i+u_j=0.
        # Every resulting branch must be impossible by the basic sweep.
        forced.append((i,j))
        Y = impose(X,V,[(i,j)])
        for frame in branches(T,Y):
            sweep(binary,frame)
        blocked.update([(i,j),(j,i),(-i,-j),(-j,-i)])
    need(needed<=blocked,'missing inequality')
    return forced


def other_template(binary, T):
    frame, = branches(T)
    _,V,D = frame
    rows,B = block_pairs(V,D)
    need(len(rows)==36 and len(V)==19 and rows==safe_rows(V,D),'wrong rows')
    for r in rows:
        need(len(set(map(abs,r)))==6 and all(p in B for p in combinations(r,2)),
             'repeated or potentially cancelling label')
    for f in MAPS:
        need(images(V,V,f,B)==B,'map changes a blocked pair')
    orders = sweep(binary,frame,True)
    need(len(orders)==len(set(orders))==1548,'wrong order count')
    covered = set()
    count = 0
    with (HERE/'proof387843.txt').open() as proof:
        for line in proof:
            k,*weights = map(int,line.split())
            need(0<=k<len(orders) and orders[k] not in covered,
                 'invalid representative')
            need(len(weights)==5*len(rows),'incorrect multiplier count')
            # Only the six-term product identities enter this proof.
            # Append zeros to disable both midpoint identities.
            c,extra = log.combine(rows,weights+[0,0])
            need(extra==0,'unexpected constant')
            seq = orders[k]
            log.verify_arcs(c,extra,B,seq)
            for f in MAPS:
                w = tuple(log.mapped(f,i) for i in seq)
                w += neg(w)
                start = w.index(seq[0])
                for step in (-1,1):
                    covered.add(tuple(w[(start+step*j)%len(w)] for j in range(len(seq))))
            count += 1
    need(covered==set(orders) and count==129,'missing representative')
    print('Record 387843 excluded by',count,'integer certificates for',len(orders),'orders')


def profile(T):
    degrees = Counter(i for t in T for i in t)
    return sorted(sorted(degrees[i] for i in t) for t in T)


def realize(cases):
    patterns = []
    for k,(filename,f) in WITNESSES.items():
        data = json.loads((ROOT/'examples'/filename).read_text())
        verify25.verify(data)
        need(sorted(f)==list(range(10)),'invalid relabeling')
        T = sorted(sorted(f[i] for i in t) for t in data['triples'])
        need(T==sorted(cases[k]),'witness class mismatch')
        patterns.append(T)
    profiles = list(map(profile,patterns))
    need(profiles[0]!=profiles[1],'classes not separated')
    # If an outsider belonged to a triple's circle, replacing any one of
    # the three labels by it would still give a realizable template.
    total = 0
    for T in patterns:
        for j,t in enumerate(T):
            for k in set(range(10))-set(t):
                for i in t:
                    alt = T.copy()
                    alt[j] = sorted((set(t)-{i}) | {k})
                    if profile(alt) not in profiles:
                        break
                else:
                    raise ValueError('an additional incidence was not ruled out')
                total += 1
    need(total==350,'missing incidence test')
    print('Both patterns realized. All',total,'potential extra incidences rejected.')


def damage_test(W, required, cases):
    key = min(TRANSFERS)
    f = TRANSFERS[key]
    (_,V,_), = branches(cases[key])
    for broken,reason in [
        ((f[1],)+f[1:],'bad map'),
        ((-f[0],)+f[1:],'linear relations are not preserved')
    ]:
        try:
            images(W,V,broken,required)
        except ValueError as error:
            need(str(error)==reason,'unexpected failure mode')
        else:
            raise ValueError('damaged map accepted')
    print('Rejected duplicate and sign-flipped transfer maps')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument('--quick',action='store_true',help='assume the 13 screen survivors')
    choice.add_argument('--packed',type=Path,help='read gzip incidence masks instead of regenerating')
    args = parser.parse_args()
    cases = {int(i):T for i,T in json.loads((HERE/'cases.json').read_text()).items()}
    need(set(cases)==set(TRANSFERS)|set(WITNESSES)|{OTHER,LAST},'unexpected case list')
    need(all(len(t)==(26 if i==LAST else 25) for i,t in cases.items()),'wrong size')
    need(cases[LAST]==json.loads((ROOT/'last.json').read_text()),'last record mismatch')
    with tempfile.TemporaryDirectory(prefix='circles25-') as tmp:
        def build(source):
            target = Path(tmp)/source.stem
            subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',
                            str(source),'-o',str(target)],check=True)
            return target
        if not args.quick:
            source = packed_records(args.packed) if args.packed else generate(build(ROOT/'census.cpp'))
            screen(build(HERE/'screen.cpp'),source,cases)
        binary = build(ROOT/'order.cpp')
        source_frame, = branches(cases[LAST])
        _,W,D = source_frame
        _,required = log.close_pairs(W,D)
        orders = sweep(binary,source_frame,True)
        log.check(source_frame,orders)
        corrections = {}
        for k,f in TRANSFERS.items():
            forced = transfer(binary,W,required,cases[k],f)
            if forced:
                corrections[k] = forced
        print('Nine transfers verified. Extra signed exclusions',corrections,flush=True)
        other_template(binary,cases[OTHER])
        realize(cases)
        damage_test(W,required,cases)
    print('Survivor check complete.' if args.quick else
          'Exactly two incidence patterns at 25. Every rich circle has exactly three points.')
    print(json.dumps({'patterns_at_25':None if args.quick or args.packed else 2,
                      'generated_census':not (args.quick or args.packed),
                      'erdos104_solved':False},separators=(',',':')))


if __name__=='__main__':
    main()
