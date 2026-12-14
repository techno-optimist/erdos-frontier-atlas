"""Replay the extension test and the 9-regular search for the 11-point upper bound."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, permutations, product, chain
import json
from math import comb
import os
import pathlib as _pathlib
from pathlib import Path
import re
import subprocess
import sys
import tempfile

sys.dont_write_bytecode=True
HERE=_pathlib.Path(__file__).resolve().parent
ROOT=HERE.parent
sys.path.insert(0,str(ROOT))
from check import fingerprints, isomorphic, reference
from exact import branches


def require(condition, message):
    if not condition:
        raise ValueError(message)


# Number of admissible labeled extensions to 32, 33 and 34 triples respectively.
EXPECTED={
    226680:(98,4,0), 244086:(38,1,0), 246906:(161,25,0),
    252420:(1,0,0), 252421:(4,0,0), 298157:(38,1,0),
    316763:(38,1,0), 347484:(64,2,0), 349576:(64,2,0),
    358250:(618,200,10), 387843:(4,0,0), 423663:(161,25,0)
}


def check_extensions():
    source=json.loads((ROOT/'classification'/'cases.json').read_text())
    parents={int(i):s for i,s in source.items() if len(s)==25}
    require(set(parents)==set(EXPECTED),"wrong 25-triple shortlist")
    totals=Counter()
    seen=defaultdict(list)
    unique=Counter()
    final=Counter()
    for idx,rows in sorted(parents.items()):
        require(len({tuple(t) for t in rows})==25 and
                all(0<=a<b<c<10 for a,b,c in rows),"bad parent")
        old=Counter(i for t in rows for i in t)
        mult=Counter(e for t in rows for e in combinations(t,2))
        require(max(mult.values())<=2,"parent exceeds pair capacity")
        pairs=[e for e in combinations(range(10),2) if mult[e]<2]
        for d in (7,8,9):
            count=0
            for chosen in combinations(pairs,d):
                link=Counter(i for e in chosen for i in e)
                if max(link.values())>2 or any(old[i]+link[i]<d for i in range(10)):
                    continue
                extension=rows+[[i,j,10] for i,j in chosen]
                count+=1
                if idx in (252420,252421):
                    final[25+d]+=1
                key=(25+d,fingerprints(11,extension))
                if not any(isomorphic(11,extension,p) for p in seen[key]):
                    seen[key].append(extension)
                    unique[25+d]+=1
                require(reference(11,extension) is None,
                        f"unexpected extension of {idx} with {d} new triples")
            require(count==EXPECTED[idx][d-7],f"extension count changed for {idx}")
            totals[25+d]+=count
    print("Distinct raw extensions from all twelve parents",dict(sorted(unique.items())))
    print("Raw extensions from the final two parents",dict(sorted(final.items())))
    print("All admissible 25-parent extensions fail the rhombus test",dict(totals),flush=True)


def prepare_filter(directory):
    # Widen storage only. The actual eleven-point checks use the same exact
    # arithmetic as the ten-point census, with no 120-bit canonicalization.
    src=(ROOT/'census.cpp').read_text()
    area=src[src.index("struct Square"):src.index("struct Level")]
    require(area.count('extra[45]')==1,"unexpected filter source")
    target=directory/"scratch"
    target.mkdir()
    (target/"filter11.hpp").write_text("""static_assert(sizeof(unsigned)==4 && sizeof(int)==4);
namespace expanded {
using census::bit;
using census::pop;
using census::u64;
using census::Set;
constexpr int N=11,T=36,M=N+T;
"""+area.replace('extra[45]','extra[55]')+"}\n")


def summary(log):
    parts=log.split("finished seconds ")
    require(log.startswith("stride 1 parents 8x12 46042 ") and len(parts)==2,
            "incomplete or sampled run")
    fields=re.findall(r"case (\d+) n9=(\d+) n10=(\d+) tested=(\d+) pass10=(\d+) n11=(\d+) pass11=(\d+)",parts[-1])
    require([row[0] for row in fields]==['0','1','2'],"missing search branch")
    numbers=[list(map(int,row[1:])) for row in fields]
    require(all(row[-1]<=1000 for row in numbers),"survivor output cap exceeded")
    return numbers


def generate():
    with tempfile.TemporaryDirectory(prefix="regular33-") as tmp:
        work=Path(tmp)
        prepare_filter(work)
        source=work/"regular.cpp"
        source.write_bytes((HERE/"regular.cpp").read_bytes())
        binary=work/"regular"
        subprocess.run([os.environ.get("CXX","c++"),"-std=c++17","-O3",
                        "-I",str(ROOT),str(source),"-o",str(binary)],check=True)
        with (work/"raw.jsonl").open("wb") as data:
            proc=subprocess.Popen([str(binary)],stdout=data,stderr=subprocess.PIPE,text=True)
            log=[]
            for line in proc.stderr:
                log.append(line)
                if line.startswith(("offset ","finished ")):
                    print(line.strip(),flush=True)
            require(proc.wait()==0,"regular generator failed")
        return (work/"raw.jsonl").read_bytes(),summary("".join(log))


def cycles(row):
    degree=Counter(i for t in row for i in t)
    if len(row)!=33 or len({tuple(t) for t in row})!=33 or not all(0<=i<j<k<11 for i,j,k in row):
        raise ValueError("invalid triple list")
    if degree!={i:9 for i in range(11)}:
        raise ValueError("not 9-regular")
    count=Counter(p for t in row for p in combinations(t,2))
    if max(count.values())>2:
        raise ValueError("pair over capacity")
    adj=[set() for _ in range(11)]
    for i,j in combinations(range(11),2):
        if count[i,j]<2:
            adj[i].add(j)
            adj[j].add(i)
    unseen=set(range(11))
    by_size=defaultdict(list)
    while unseen:
        path=[]
        i=min(unseen)
        while True:
            path.append(i)
            unseen.remove(i)
            choices=adj[i]&unseen
            if not choices:
                break
            i=min(choices)
        if path[0] not in adj[path[-1]]:
            raise ValueError("deficiency component is not a cycle")
        by_size[len(path)].append(tuple(path))
    return by_size


def orientations(path):
    return sorted({p[i:]+p[:i] for p in (path,path[::-1]) for i in range(len(path))})


def group_orders(paths):
    for order in permutations(paths):
        for oriented in product(*(orientations(t) for t in order)):
            yield tuple(chain.from_iterable(oriented))


def relabel(row,image):
    return sorted(sorted(image[i] for i in t) for t in row)


def canonical(row):
    by_size=cycles(row)
    best=None
    for blocks in product(*(group_orders(by_size[k]) for k in sorted(by_size))):
        image=[0]*11
        for j,i in enumerate(chain.from_iterable(blocks)):
            image[i]=j
        # Unbounded Python integers carry every one of the 165 possible bits.
        code=sum(1<<(comb(k,3)+comb(j,2)+i) for i,j,k in relabel(row,image))
        if best is None or code<best:
            best=code
            perm=image
    return best,perm


def check_regular(data,counts):
    rows=[json.loads(s) for s in data.splitlines()]
    require(len(rows)==sum(t[-1] for t in counts),"wrong survivor file size")
    classes={}
    for index,row in enumerate(rows):
        key,image=canonical(row)
        if key not in classes:
            classes[key]=(index,[image.index(i) for i in range(11)])
        first,inverse=classes[key]
        transform=[inverse[i] for i in image]
        require(sorted(transform)==list(range(11)) and
                relabel(row,transform)==sorted(rows[first]),"relabeling failed")
        require(reference(11,row) is not None,"generator/reference disagreement")
        # No deduplication is used for these exclusions.
        require(next(branches(row),None) is None,f"open realization branch at record {index}")
    print("All",len(rows),"raw regular survivors excluded by exact four-term branching.")
    print("Distinct regular survivor classes",len(classes))
    return len(classes)


def damage_test(data,counts):
    row=json.loads(data.splitlines()[0])
    for index,t in enumerate(row):
        alternatives=[list(p) for p in combinations(range(11),3) if list(p) not in row]
        if alternatives:
            row[index]=alternatives[0]
            break
    for run,message in [
        (lambda: check_regular(data.split(b"\n",1)[1],counts),"wrong survivor file size"),
        (lambda: cycles(row),"not 9-regular"),
        (lambda: summary("stride 10 parents 8x12 46042 sampled"),"incomplete or sampled run")
    ]:
        try:
            run()
        except ValueError as error:
            require(str(error)==message,"unexpected damage-test result")
        else:
            raise ValueError("damaged record passed")
    print("Rejected a truncated list, incorrect degrees and a sampled run")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick",action="store_true",help="trust the supplied regular census file")
    args=parser.parse_args()
    check_extensions()
    record=json.loads((HERE/"summary.json").read_text())
    data=(HERE/"regular33.jsonl").read_bytes()
    require(sha256(data).hexdigest()==record["sha256"],"unexpected survivor digest")
    counts=record["counts"]
    require(len(counts)==3 and all(len(x)==6 and x[-1]<=1000 for x in counts),
            "bad run summary or capped output")
    if not args.quick:
        rerun,actual=generate()
        require(actual==counts and rerun==data,"full regular census differs")
        print("Regular census reproduced byte for byte.")
    require(check_regular(data,counts)==record["classes"],"class count changed")
    damage_test(data,counts)
    print("Stored regular list checked." if args.quick else "Full eleven-point upper-bound step checked.")


if __name__=="__main__":
    main()
