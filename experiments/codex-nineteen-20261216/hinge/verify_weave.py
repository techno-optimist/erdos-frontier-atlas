"""Verify the non-clique union, including every labeled upper partition."""
import argparse
from collections import defaultdict
import importlib.util
from pathlib import Path
import subprocess
import sys


def load_module(folder):
    spec = importlib.util.spec_from_file_location("parity_stream", folder / "stream.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    # The parity reader discards moves once a shape is settled. Rebuild the
    # remaining dictionary to release the old hash table's empty slots. Edge
    # pairs are immutable and can also share storage across graph blocks.
    edge_table={(i,j):(i,j) for i in range(20) for j in range(20)}
    class CompactBlock(module.Block):
        def close(self,language):
            super().close(language)
            self.moves={k:v for k,v in self.moves.items()}
            self.edges=tuple(edge_table[e] for e in self.edges)
    module.Block=CompactBlock
    return module


def pair_ids(row):
    # Check the complete byte tokens before asking the other reader for trees.
    # int() and formatted stream extraction do not accept the same spellings.
    fields = row.split()
    if len(fields) < 2:
        raise ValueError("missing tree IDs")
    for word, limit in zip(fields, (317955, 48629)):
        if (not word.isdigit() or len(word) > 6 or len(word) > 1 and word[0] == 48
                or int(word) >= limit):
            raise ValueError("invalid tree ID")
    return int(fields[0]), int(fields[1])


def partition(row, references, tops, groups):
    i,j,h,*maps=map(int,row.split())
    if len(maps)!=57 or h<0 or h>=len(tops):
        raise ValueError("malformed upper partition")
    ref=list(map(int,references.split()))
    if len(ref)!=38:raise ValueError("incomplete tree references")
    serial,g=tops[h]
    graphs=(list(g.adj)+[0]*(19-len(g.adj)), ref[:19], ref[19:])
    actual=[0]*19
    for k,adj in enumerate(graphs):
        p=maps[19*k:19*(k+1)]
        if sorted(p)!=list(range(19)):raise ValueError("expected a permutation")
        for x in range(19):
            for y in range(x):
                if adj[p[x]]>>p[y]&1:
                    if actual[x]>>y&1:raise ValueError("edge used twice")
                    actual[x]|=1<<y
                    actual[y]|=1<<x
    if any(bool(actual[x]>>y&1)!=(x!=y and x+y<19)
           for x in range(19) for y in range(19)):
        raise ValueError("incorrect partition of H19")
    groups[i,j].add(serial)


def verify(args):
    module=load_module(args.folder)
    rows=args.pairs.read_bytes().splitlines()
    for row in rows:
        pair_ids(row)
    references=(subprocess.check_output([args.runner,'--trees',args.pairs]).splitlines()
                if rows else [])
    if not (rows or args.universal) or len(rows)!=len(references):
        raise ValueError("missing upper placements")
    args15=[args.runner,args.folder/'hosts15.txt',args.folder/'extra17.txt',
            args.instructions,args.weak]
    rooted,shapes=module.catalogue(15)
    with subprocess.Popen(args15,stdout=subprocess.PIPE) as proc:
        try:
            blocks,arcs,language=module.parse(proc.stdout,15,rooted,shapes)
        except BaseException:
            proc.kill()
            raise
        if proc.wait():raise ValueError("generator failed")
    tops=[(j,b) for j,b in enumerate(blocks) if b.k==15]
    if tops[0][1].adj!=module.half(15) or tops[-1][1].adj!=module.half(15):
        raise ValueError("invalid end markers")
    tops=tops[1:-1]
    used=set()
    if args.universal:
        for j,row in enumerate(args.universal.read_text().splitlines()):
            i,block=tops[j]
            if block.adj!=tuple(map(int,row.split())) or not language.accepts(15,(i,)):
                raise ValueError("unsupported universal host")
            print("universal",j, *block.adj)
            used.add(i)
    groups=defaultdict(set)
    for row,ref in zip(rows,references):
        partition(row,ref,tops,groups)
    if sorted(used.union(*groups.values()))!=[i for i,_ in tops]:
        raise ValueError("unreferenced host")
    for key,ids in sorted(groups.items()):
        if not language.accepts(15,tuple(sorted(ids))):
            unresolved=language.all[15]
            for i in ids:unresolved&=~blocks[i].safe
            examples=[]
            while unresolved and len(examples)<6:
                t=(unresolved&-unresolved).bit_length()-1
                unresolved&=unresolved-1
                children=set()
                for i in ids:children.update(blocks[i].moves.get(t,()))
                if language.accepts(13,tuple(sorted(children))):continue
                left=language.all[13]
                for j in children:left&=~blocks[j].safe
                examples.append((t,len(children),(left&-left).bit_length()-1))
            raise ValueError(f"incomplete union for {key}, failed shape examples {examples}")
        print(*key)
    print(f"PASS {len(groups)} pairs, {len(rows)} placements, {len(tops)} hosts, "
          f"{len(blocks)} blocks, {arcs} injections",file=sys.stderr)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ("runner","folder","instructions","weak","pairs"):
        p.add_argument(arg,type=Path)
    p.add_argument("--universal",type=Path)
    args=p.parse_args()
    args.runner=args.runner.resolve()
    verify(args)
