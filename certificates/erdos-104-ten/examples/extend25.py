"""Three exact lower bounds using the original ten-point solution."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json
import sys as _sys, pathlib as _pathlib
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent))
from verify25 import coord,diff,forms,l1,require,verify

A = (0,1,2,1,0,0,-1,0,-1,-2)
B = (0,1,1,-2,-1,2,-2,1,0,0)
C = (0,0,0,0,1,1,-1,-1,0,0)


def certificates():
    data = json.loads(Path(__file__).with_name('witness25.json').read_text())
    verify(data)
    z = [Q(t,data['denominator']) for t in data['numerators']]
    r = Q(data['radius'])
    rows = data['matrix']
    edges = forms(rows,data['triples']) + [(1,)+(0,)*9]
    unit = set(edges) | {tuple(-x for x in a) for a in edges}

    def separated(group):
        for a,b in combinations(group,2):
            t = diff(a,b)
            x,y = coord(t,z)
            require(x*x+y*y>(2*r*l1(t[1:]))**2,"possible coincidence")

    for extra,target in [((A,),28),((B,C),31),((A,B,C),34)]:
        points = list(map(tuple,rows[:10])) + list(extra)
        neighbors = defaultdict(set)
        for i,p in enumerate(points):
            for v in unit:
                neighbors[diff(p,v)].add(i)
        centers = {c:sorted(t) for c,t in neighbors.items() if len(t)>=3}
        separated(points)
        separated(centers)
        require(len(centers)>=target,"too few circles")
        print(f"PASS: {len(points)} points, {len(centers)} distinct unit circles")
        yield points,centers


if __name__=='__main__':
    list(certificates())
