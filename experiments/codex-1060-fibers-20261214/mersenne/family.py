"""The six starting values. Run python3 -IB family.py. No large Mersenne numbers are built."""
from collections import Counter
import pathlib as _pathlib
import sys
from math import prod, gcd
import json
HERE = _pathlib.Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
from certify import require,prime,run

# A pair p,e denotes p^e. Unpaired entries are primes to the first power.
K = [(3,2),5,7,(11,3),(17,6),(19,8),(31,3),41,43,(47,5),(53,3),(67,2),
     79,131,181,229,307,313,331,409,701,757,1723,2999,3221,3833,13999,14621,45319,70841]
Z = [
 [137,631,1093,11093,88741],
 [59,151,337,421,(673,4),45293,59221],
 [(29,2),(89,3),(233,3),449,691,6653,95483851],
 [(97,9),257,491,983,1153,3169,4231,5573,7213,178813,240813217],
 [191,199,2333,(5779,3),41611,12760031],
]
def factor(n):
    p=2
    while p*p<=n:
        while n%p==0:
            yield p
            n//=p
        p+=1 if p==2 else 2
    if n!=1:yield n

def build():
    F=Counter();used=set();rows=[]
    for i,terms in enumerate([K]+Z):
        r=1
        for item in terms:
            p,e=item if isinstance(item,tuple) else (item,1)
            require(p>2 and prime(p) and p not in used)
            used.add(p);r*=p**e
            F[p]+=e;F.update(factor((p**(e+1)-1)//(p-1)))
        if i==0:F[2]-=1
        rows.append((r,dict(f=7+i,g=6,start=13,factors_of_C=sorted(F.items()))))
    return rows

def extension(F):
    a=F[2]
    require(a+1<13*17-13-17)
    C=prod(p**e for p,e in F.items())
    inputs=[q**j*((q**(j+1)-1)//(q-1)) for q,e in F.items() if q>2 for j in range(1,e+1)]
    # Every Mersenne prime has prime exponent. Check all prime exponents through the finite cutoffs.
    for p in range(13,max(a+1,max(inputs).bit_length())+1):
        m=2**p-1
        if prime(p):
            require(C%m and all(t%m for t in inputs))
            require(all((C*m)%((1<<b)-1) for b in range(2*p,a+2+p,p)))
def verify():
    rows=build()
    results=[]
    expected = json.loads((HERE/'family.json').read_text())
    require(json.loads(json.dumps([row for r,row in rows]))==expected, "seed recipe mismatch")
    prior_f=[];prior_g=[];attained=set()
    for i,(r,row) in enumerate(rows):
        extension(dict(row['factors_of_C']))
        f,g=run(row)
        require(row['factors_of_C'][0]==(2,[53,60,69,79,95,115][i]))
        results.append((f,g))
        if i:
            require(all(gcd(u,r)==1 for u in prior_f+prior_g))
            require({u*r for u in prior_g}==set(g))
            new=set(f)-{u*r for u in prior_f}
            require(len(new)==1)
            u=new.pop()
            require((u&-u).bit_length()-1==[7,3,5,2,13][i-1])
        else:require(r in g)
        prior_f=f;prior_g=g
        attained.update(len(f)+len(g)*t for t in range(49))
    require(attained==set(range(7,301)))
    print("All six rows give 7 through 300, using 48 Mersenne primes with exponent at least 13.")
    return results


if __name__=='__main__':
    verify()
