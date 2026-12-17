"""Check the non-clique supplement using just the reachable earlier blocks."""
import argparse
import base64
import hashlib
import lzma
from pathlib import Path
import subprocess
import sys
import tempfile

HERE=Path(__file__).resolve().parent


def read(path):
    data=path.read_bytes()
    if path.name.endswith(".xz.txt"):
        data=lzma.decompress(base64.b64decode(b"".join(data.split()),validate=True))
    return data.splitlines()


def trim(upper,lower,base):
    used=set()
    for row in upper:
        refs=list(map(int,row.split(b' :')[1].split()))
        if any(v<0 or v>=base+len(lower) for v in refs):
            raise ValueError("child reference out of range")
        used.update(v for v in refs if v>=base)
    order=sorted(used)
    lookup={x:base+j for j,x in enumerate(order)}
    copied=[]
    for row in upper:
        stem,children=row.split(b' :')
        next_ids=[lookup.get(x,x) for x in map(int,children.split())]
        copied.append(stem+b' : '+b' '.join(str(v).encode()for v in next_ids))
    return copied,[lower[x-base] for x in order]


def extract(args,base_dir):
    data=read(args.supplement)
    if data[0]!=b"WEAVE1":raise ValueError("unrecognized package")
    i=data.index(b"DATA")
    labels=[];pairs=[];masks=[]
    for row in data[1:i]:
        token,*parts=row.split()
        if token==b"U":
            labels.append(b' '.join(parts))
        elif token==b"M":
            a,b,h,maps=parts
            if len(maps)!=57 or any(v<65 or v>83 for v in maps):
                raise ValueError("invalid placement alphabet")
            pairs.append(b' '.join([a,b,h]+[str(v-65).encode()for v in maps]))
        elif token==b"W":
            masks.append(b' '.join(parts))
        else:raise ValueError("unknown metadata")
    if not labels:raise ValueError("a universal witness is required")
    lower=[];middle=[];tops=[]
    marker=data[-1]
    def append(rows,take_top):
        if rows[-1]!=marker:raise ValueError("root mismatch")
        for row in rows[:-1]:
            if row.startswith(b"11 "):lower.append(row)
            elif row.startswith(b"13 "):middle.append(row)
            elif row.startswith((b"15 U ",b"15 P ")):
                # Treat a positive label as a claim to check independently.
                if take_top:tops.append(b'15 P '+row[5:])
            else:raise ValueError("bad instruction")
    for f in ('data120.txt','extra250.xz.txt','extra505.xz.txt'):
        append(read(args.destinations/f),False)
    if (len(lower),len(middle))!=(9257+9967-2657,28623+68254-1209):
        raise ValueError("unexpected prior bank")
    append(data[i+1:],True)
    if len(tops)!=len(masks):raise ValueError("missing mask lines")
    # Before any extensions, the parity certificate has 2,657 and 1,209
    # blocks at orders 11 and 13. Keep those numbers unchanged.
    tops,middle=trim(tops,middle,1209)
    middle,lower=trim(middle,lower,2657)
    payload=b'\n'.join(lower+middle+tops+[marker])+b'\n'
    for filename,table in (('universal',labels),('pairs',pairs),('masks',masks)):
        (base_dir/filename).write_bytes(b''.join(row+b'\n' for row in table))
    print("Replay",len(lower),len(middle),len(tops),"expanded",len(payload),
          hashlib.sha256(payload).hexdigest(),file=sys.stderr)
    return payload


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for arg in ("runner","parity","destinations","supplement"):
        parser.add_argument(arg,type=Path)
    args=parser.parse_args()
    with tempfile.TemporaryDirectory() as directory:
        base=Path(directory)
        payload=extract(args,base)
        cmd=[sys.executable,'-IB',HERE/'verify_weave.py',args.runner.resolve(),
             args.parity,'-',base/'masks',base/'pairs','--universal',base/'universal']
        subprocess.run(cmd,input=payload,check=True)


if __name__=="__main__":
    main()
