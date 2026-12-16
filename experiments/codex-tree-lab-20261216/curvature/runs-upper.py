"""Small exact checks for runs-upper.md. Python 3.9+, no dependencies."""
from fractions import Fraction as F
from itertools import product
import json


def require(ok, why):
    if not ok:
        raise ArithmeticError(why)


def groups_from_matching(parent):
    # A largest-numbered remaining vertex is always a leaf or isolated.
    alive=set(range(len(parent)))
    groups=[]
    while alive:
        v=max(alive)
        alive.remove(v)
        p=parent[v]
        if p in alive:
            groups.append((v,p))
            alive.remove(p)
        else:
            groups.append((v,))
    return groups


def independent(parent):
    for mask in range(1<<len(parent)):
        if all(((mask>>i)&(mask>>p)&1)==0 for i,p in enumerate(parent) if p>=0):
            yield mask


def check_encoding(parent,masks):
    groups=groups_from_matching(parent)
    require(len(groups)==max(bin(x).count("1") for x in masks), "matching size")
    codes=set()
    for mask in masks:
        filled=tuple(any((mask>>i)&1 for i in group) for group in groups)
        bits=tuple((mask>>group[1])&1 for group in groups if len(group)==2)
        require(sum(filled)==bin(mask).count("1"), "one per group")
        codes.add((filled,bits))
    require(len(codes)==len(masks), "code not injective")


def check_law(parent,masks,lam):
    n=len(parent)
    children=[[i for i,p in enumerate(parent) if p==v] for v in range(n)]
    t,D=[None]*n,[None]*n
    for v in reversed(range(n)):
        odds=lam
        D[v]=F(1)
        for w in children[v]:
            odds*=1-t[w]
            D[v]-=t[w]*D[w]
        t[v]=odds/(1+odds)
    # Use explicit masks to compute moments and parent vacancy probabilities.
    powers=[lam**bin(x).count("1") for x in masks]
    Z=sum(powers)
    mu=sum(x*bin(m).count("1") for m,x in zip(masks,powers))/Z
    var=sum(x*(bin(m).count("1")-mu)**2 for m,x in zip(masks,powers))/Z
    marg=[]
    proxy=F(0)
    for v,p in enumerate(parent):
        open_prob=1 if p<0 else 1-marg[p]
        marg.append(open_prob*t[v])
        proxy+=open_prob*t[v]*(1-t[v])*D[v]**2
    require(var==proxy and mu==sum(marg), "martingale identity")

    # Enumerate all antichains in each rooted subtree implicitly. An antichain
    # either contains the root alone or combines child antichains. Here s=128
    # is a deliberately conservative even power at all three test activities.
    mass=[None]*n
    for v in reversed(range(n)):
        descendant=sum((t[v]*t[w])**64*mass[w] for w in children[v])
        mass[v]=max(1,descendant)
        require(mass[v]==1, "antichain sum")
    return max(sum(t[v]*t[w] for w in children[v]) for v in range(n))


def main():
    cases=encodings=0
    for n in range(1,7):
        for p in product(*(range(-1,i) for i in range(n))):
            masks=list(independent(p))
            encodings+=len(masks)
            check_encoding(p,masks)
            for lam in (F(1,3),F(5),F(40)):
                check_law(p,masks,lam)
                cases+=1
    # The center with three two-vertex arms needs a larger exponent than 2.
    p=(-1,0,1,0,3,0,5)
    bad=check_law(p,list(independent(p)),F(40))
    require(bad>1, "missing exponent-two counterexample")
    print(json.dumps({"forests":cases//3, "laws":cases, "encodings":encodings,
                      "extra_example_max_row_sum_squares":str(bad)}))


if __name__=="__main__":
    main()
