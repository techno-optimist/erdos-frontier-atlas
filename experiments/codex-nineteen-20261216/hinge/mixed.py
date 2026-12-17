"""Expand mixed-pair instructions to an ordinary WEAVE1 supplement."""
import argparse
import base64
import hashlib
import lzma
from pathlib import Path
from collections import defaultdict
import subprocess
import sys

# Node limit, distinct graphs, retained graphs, missing edges, signed traversal seed.
RUNS=[
    ((8500000,14500,34,1,-857),),
    ((12000000,17000,40,1,-857),),
    ((60000000,50000,60,1,-7),(30000000,36000,50,2,-73),(28000000,36000,30,2,87)),
]


def upper(program,recipe,keys,duty=1):
    request=''.join(f'{key}\n' for key in keys).encode()
    options={key:[] for key in keys}
    for command in RUNS[recipe]:
        args=[program,*map(str,command),str(duty)]
        response=subprocess.run(args,input=request,capture_output=True,check=True)
        for line in response.stdout.splitlines():
            head,graph,maps=line.split(b':')
            r,b,_=head.split()
            key=(r+b' '+b).decode('ascii')
            options[key].append((tuple(map(int,graph.split())),bytes(map(int,maps.split()))))
    return options


def graph_text(g):
    return b' '.join(str(w).encode() for w in g)


def row(level,g,indices):
    return str(level).encode()+b' P '+graph_text(g)+b' : '+graph_text(indices)


def make(common,extra,hosts,weak,placements):
    lines=common.splitlines()
    if not lines[-2].startswith(b'15 U '):raise ValueError('missing universal witness')
    data=[b'WEAVE1',b'U '+lines[-2].split(b' :')[0][5:]]
    for key,index,proof in placements:
        if len(proof)!=57 or max(proof)>18:raise ValueError('invalid permutation length')
        data.append(b'M '+key.encode()+b' '+str(index+1).encode()+b' '+bytes(v+65 for v in proof))
    data.append(b'W')
    for mask in weak:data.append((b'W '+graph_text(mask)).rstrip())
    data.append(b'DATA')
    data.extend(lines[:-2])
    data.extend(extra)
    data.append(lines[-2])
    data.extend(hosts)
    data.append(lines[-1])
    return b'\n'.join(data)+b'\n'


class Reader:
    def __init__(self,word):
        self.word=word
        self.pos=0

    def take(self,k):
        end=self.pos+k
        if end>len(self.word):raise ValueError('unexpected end')
        out=self.word[self.pos:end]
        self.pos=end
        return out

    def number(self):
        n=0
        for j in range(5):
            x=self.take(1)[0]
            n|=(x&127)<<(7*j)
            if x<128:return n
        raise ValueError('bad integer')

    def series(self):
        values=[]
        v=0
        for _ in range(self.number()):
            v+=self.number()
            values.append(v)
        return values

    def graph(self):
        n=self.take(1)[0]
        if not 13<=n<=17:raise ValueError('bad graph order')
        bits=int.from_bytes(self.take((n*(n-1)//2+7)//8),'little')
        a=[0]*n
        for i in range(n):
            for j in range(i):
                if bits&1:
                    a[i]|=1<<j
                    a[j]|=1<<i
                bits>>=1
        if bits:raise ValueError('bad padding')
        return a


def automatic(executable,bank,graphs,duty):
    if executable is None:raise ValueError('order-11 child helper required')
    data=bytearray(bank)
    data+=str(len(graphs)).encode()+b'\n'
    for g in graphs:
        data+=str(len(g)).encode()+b' '+graph_text(g)+b'\n'
    output=subprocess.check_output([executable,str(duty)],input=data)
    lists=[list(map(int,row.split())) for row in output.splitlines()]
    if len(lists)!=len(graphs) or any(not row for row in lists):raise ValueError('invalid automatic references')
    return lists


def expand(word,program,duty,children=None,index_only=False):
    r=Reader(word)
    version=r.take(5)
    if version not in (b'MIX01',b'MIX02'):raise ValueError('bad version')
    common=r.take(r.number())
    first=28623+68254+sum(t.startswith(b'13 ')for t in common.splitlines())
    graphs=[r.graph()for _ in range(r.number())]
    references=[r.series()for _ in graphs]
    if version==b'MIX02':
        bank=r.take(r.number())
        if not index_only:
            pending=[i for i,x in enumerate(references) if not x]
            generated=automatic(children,bank,[graphs[i]for i in pending],duty)
            for i,seq in zip(pending,generated):references[i]=seq
    if not index_only:extra=[row(13,g,seq)for g,seq in zip(graphs,references)]
    labels=r.series()+list(range(first,first+len(graphs)))
    supports=[sorted(labels[j]for j in r.series())for _ in range(r.number())]
    weak=[r.series()for _ in range(len(supports))]
    choices={}
    by_run=defaultdict(list)
    for _ in range(r.number()):
        key=f'{r.number()} {r.number()}'
        mode=r.number()
        if key in choices or mode>=len(RUNS):raise ValueError('bad pair or mode')
        choices[key]=r.series()
        by_run[mode].append(key)
    expected=r.take(32)
    if r.pos!=len(word):raise ValueError('surplus data')
    if index_only:return ''.join(x+'\n'for x in choices).encode('ascii')
    generated={}
    for mode,keys in by_run.items():
        generated.update(upper(program,mode,keys,duty))
    ids={}
    maps=[]
    for key,index in choices.items():
        for j in index:
            g,proof=generated[key][j]
            maps.append((key,ids.setdefault(g,len(ids)),proof))
    if len(ids)!=len(supports):raise ValueError('destination count')
    hosts=[row(15,g,supports[i])for g,i in ids.items()]
    final=make(common,extra,hosts,weak,maps)
    if hashlib.sha256(final).digest()!=expected:
        raise ValueError('expanded instruction digest mismatch')
    print('Recovered',len(choices),'pairs',len(maps),'placements',len(hosts),
          'partial hosts',len(final),'bytes',expected.hex(),file=sys.stderr)
    return final


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('program',type=Path,nargs='?')
    p.add_argument('file',type=Path)
    p.add_argument('--children',type=Path)
    p.add_argument('--pairs',action='store_true',help='list the claimed pairs without checking their witnesses')
    p.add_argument('--duty',type=float,default=1.)
    args=p.parse_args()
    data=lzma.decompress(base64.b64decode(b''.join(args.file.read_bytes().split()),validate=True))
    child=args.children.resolve() if args.children else None
    program=args.program.resolve() if args.program else None
    if not program and not args.pairs:p.error('upper search program required for expansion')
    sys.stdout.buffer.write(expand(data,program,args.duty,child,args.pairs))
