"""Verify three 25-circle realizations and distinguish their point sets."""
from collections import Counter
from pathlib import Path
from fractions import Fraction as Q
import json
import sys as _sys, pathlib as _pathlib
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent))
from verify25 import verify, require, coord, diff, l1


def degrees(data):
    return sorted(Counter(i for t in data['triples'] for i in t).values())


def main():
    A,B,C = [json.loads(Path(__file__).with_name(name).read_text())
             for name in ('witness25.json','witness25-alt.json','witness25-second.json')]
    for data in [A,B,C]:
        verify(data)
    h = [0,3,9,1,2,4,5,7,6,8]
    require(sorted(h)==list(range(10)),"not a permutation")
    mapped = sorted(sorted(h[i] for i in t) for t in A['triples'])
    require(mapped==sorted(sorted(t) for t in B['triples']),"not an isomorphism")
    require(degrees(A)!=degrees(C),"same degree list")
    # A and B have the same incidence pattern but different minimum distances.
    z = [Q(t,A['denominator']) for t in A['numerators']]
    t = diff(A['matrix'][7],A['matrix'][9])
    x,y = coord(t,z)
    v = Q(B['separations'][0])-2*Q(A['radius'])*l1(t[1:])
    require(v>0 and x*x+y*y<v*v,"spacing comparison failed")
    print("PASS: first two patterns isomorphic, with different minimum distances")
    print("First pattern degrees",degrees(A))
    print("Second pattern degrees",degrees(C))


if __name__=='__main__':
    main()
