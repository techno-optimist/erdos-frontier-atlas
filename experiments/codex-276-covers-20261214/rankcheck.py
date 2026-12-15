"""Independent unsaturated enumeration of all possible rank multisets.

Run beside primefree.py and slopes.py, or pass the primefree.py directory.
"""
from itertools import combinations, groupby, product
from math import lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
if len(sys.argv)>1:
    sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
import primefree
from slopes import need, ranked_primes


def sets():
    # Accept both versions, with the cutoff set globally or explicitly.
    options = dict(cutoff=270)
    if hasattr(primefree, "UNIT"):
        primefree.CAP = 270
        primefree.UNIT = lcm(*range(1,primefree.CAP+1))
        options.clear()
    # LIMIT is the code's anonymous marker. Thus the skip rule applies
    # within the same rank, but never excludes proper multiples.
    slots = [(r,primefree.LIMIT) for r,p in primefree.tables(**options)]
    hits = primefree.search(slots,17,**options)
    ranks = {tuple(r for r,h in v) for _,v in hits}
    need((len(hits),len(ranks))==(68,17))
    systems = set()
    possible = set()
    for row in sorted(ranks):
        choices = []
        for r, copies in groupby(row):
            d = len(list(copies))
            choices.append([tuple((r,p) for p in labels)
                            for labels in combinations(ranked_primes(r),d)])
        for res in product(*choices):
            systems.add(sum(res,()))
            possible.add(row)
    print("Actual rank multisets",len(possible),"prime sets",len(systems))
    print("Excluded",sorted(ranks-possible))
    need(len(possible)==16 and len(systems)==22)
    return systems


if __name__=="__main__":
    found=sets()
    if len(sys.argv)>2:
        from slopes import candidates
        need(sorted(found)==sorted(candidates(sys.argv[2])))
        print("Matches private-residue expansion")
