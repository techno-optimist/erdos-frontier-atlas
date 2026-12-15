"""Independent density by direct intersection counts grouped by tree orbit."""
from collections import defaultdict,Counter
from math import prod,gcd,comb
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from all17 import classify,signature,coordinates,need


def rows(jobs):
    core = set.intersection(*(set(pr) for path,pr in jobs))
    extra = set.union(*(set(pr) for path,pr in jobs)) - core
    groups,table = {},defaultdict(list)
    for path,pr in jobs:
        sub = tuple(p for p in pr if p in core)
        cur = tuple((r,h) for (r,h),p in zip(path,pr) if p in core)
        key = sub,signature(cur)
        fixed = groups.setdefault(key,cur)
        targets = dict(zip(sub,fixed))
        cols = []
        for q in (2,3,5):
            tests = []
            for j,p in enumerate(pr):
                if p not in core:
                    continue
                r,h = targets[p]
                v = 1
                while not r%(q*v):
                    v *= q
                tests.append((j,h,v))
            cols.append([row for row in coordinates(path,q)
                         if all((row[j]-h)%v==0 for j,h,v in tests)])
        need(all(cols))
        for xyz in product(*cols):
            rule = {p:sum(vals)%r for (r,h),p,vals in zip(path,pr,zip(*xyz)) if p in extra}
            table[key].append(rule)
    out = []
    for key,cur in groups.items():
        size = prod(len(coordinates(cur,q)) for q in (2,3,5))
        out.append((size,table[key]))
    print("common orbit sizes with fiber counts", [(n,len(rows)) for n,rows in out])
    return core,extra,out


def count(core,extra,groups):
    denom = prod(p+1 for p in core|extra)
    moments = Counter({0:denom})
    stats = Counter()
    def visit(rule,choices,k,n):
        for j,row in enumerate(choices):
            joint = {**rule,**row}
            stats[k] += 1
            moments[k] += n*prod(p+1 for p in extra-joint.keys())
            compatible = [x for x in choices[j+1:]
                          if all(x.get(p,h)==h for p,h in row.items())]
            visit(joint,compatible,k+1,n)
    for n,choices in groups:
        visit({},choices,1,n)
    print("cliques by size",sorted(stats.items()))
    exact = {}
    for k in reversed(range(max(moments)+1)):
        exact[k] = moments[k]-sum(comb(j,k)*v for j,v in exact.items())
    print("multiplicities",sorted(exact.items()))
    need(denom==369255150634280458550494925787818149351358522847154556561505281692623962112000)
    need(denom-exact[0]==56508538249861725524931508190540150702991581105953996800)
    need(max(exact)==9 and exact[9]==29859840 and min(exact.values())>0)


if __name__=="__main__":
    count(*rows(classify()))
