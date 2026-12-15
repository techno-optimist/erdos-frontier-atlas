"""Check that the 78,445 generated 9-point parents are pairwise nonisomorphic.

This diagnostic reruns the generator and retains compact rows only in memory.
Hash collisions trigger more exhaustive comparisons. They cannot hide an
isomorphism because isomorphic structures have identical walk signatures.
"""
from collections import Counter
import json
import subprocess
import time
import sys as _sys, pathlib as _pathlib
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent))
from check import census_binary, fingerprints, isomorphic


def main(exe):
    start = time.monotonic()
    proc = subprocess.Popen([exe, "9", "19", "8"],stdout=subprocess.PIPE,
                            stderr=subprocess.DEVNULL)
    groups={}
    counts=Counter()
    comparisons=0
    with proc.stdout:
        for line in proc.stdout:
            s=json.loads(line)
            key=hash(fingerprints(9,s))
            group=groups.setdefault(key,[])
            for previous in group:
                comparisons+=1
                if isomorphic(9,s,json.loads(previous)):
                    raise ValueError("repeated isomorphism class")
            group.append(line)
            counts[len(s)]+=1
            if sum(counts.values())%10000==0:
                print(sum(counts.values()),"checked",comparisons,"direct comparisons",
                      round(time.monotonic()-start,2),"s")
    if proc.wait() or counts!={19:76748,20:1675,21:22}:
        raise ValueError("incomplete parent census")
    print(sum(counts.values()),"pairwise nonisomorphic",dict(counts),
          len(groups),"invariant buckets",comparisons,"direct comparisons",
          round(time.monotonic()-start,2),"s")


if __name__=="__main__":
    with census_binary() as exe:
        main(exe)
