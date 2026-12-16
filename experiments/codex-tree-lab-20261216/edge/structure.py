"""Small exact controls for defect.md, glue.md and near.md. Python 3.9+."""
from fractions import Fraction as F
from math import ceil
import json


def need(ok,why):
    if not ok:
        raise ArithmeticError(why)


def extend(tree):
    """Graft one leaf in each position of the rooted shape."""
    yield tuple(sorted(tree+((),)))
    for i,child in enumerate(tree):
        for item in extend(child):
            yield tuple(sorted(tree[:i]+(item,)+tree[i+1:]))


def layout(tree):
    parent=[]
    children=[]
    below=[]
    def visit(shape,p):
        v=len(parent)
        parent.append(p)
        children.append([])
        below.append(1<<v)
        for child in shape:
            w=visit(child,v)
            children[v].append(w)
            below[v]|=below[w]
        return v
    visit(tree,-1)
    return parent,children,below


def subsets(mask):
    a=mask
    while True:
        yield a
        if not a:
            return
        a=(a-1)&mask


def check(tree,L,out):
    parent,children,below=layout(tree)
    n=len(parent)
    full=(1<<n)-1
    masks=range(full+1)
    bits=[bin(u).count("1") for u in masks]
    adj=[0]*n
    for i,j in enumerate(parent):
        if j>=0:
            adj[i]|=1<<j
            adj[j]|=1<<i
    edges=[0]*(full+1)
    neighbors=edges[:]
    degree=edges[:]
    for u in range(1,full+1):
        v=(u&-u).bit_length()-1
        w=u^(1<<v)
        neighbors[u]=neighbors[w]|adj[v]
        edges[u]=edges[w]+bits[adj[v]&w]
        degree[u]=degree[w]+bits[adj[v]]

    # Subset sums of partition function, first moment and maximum size.
    weights=[0 if edges[u] else L**bits[u] for u in masks]
    Z=weights[:]
    T=[bits[u]*Z[u] for u in masks]
    A=[0 if edges[u] else bits[u] for u in masks]
    for j in range(n):
        bit=1<<j
        for u in masks:
            if u&bit:
                Z[u]+=Z[u^bit]
                T[u]+=T[u^bit]
                A[u]=max(A[u],A[u^bit])

    mu=F(T[full],Z[full])
    variance=sum(F(w*bits[u]**2,Z[full]) for u,w in enumerate(weights) if w)-mu**2
    cov=[]
    for v in range(n):
        rest=full^(1<<v)
        cov.append((mu-F(T[rest],Z[rest]))*F(Z[rest],Z[full]))
    need(sum(cov)==variance,"sum of covariances")
    v=max(range(n),key=cov.__getitem__)
    rest=full^(1<<v)
    x=mu-F(T[rest],Z[rest])
    need(x>=variance/n>0,"positive displacement")
    k=ceil(2/x)
    vacant=Z[full]**k
    occupied=L*Z[rest]**k
    moment=k*T[full]*Z[full]**(k-1)+occupied+L*k*T[rest]*Z[rest]**(k-1)
    alpha=max(k*A[full],1+k*A[rest])
    rho=F(occupied,vacant+occupied)
    need(F(moment,vacant+occupied)==k*mu+rho*(1-k*x),"hub conditional mean")
    need(moment*A[full]*Z[full]<alpha*T[full]*(vacant+occupied),"ratio falls")
    out["hubs"]+=1

    # Condition on an arbitrary subset S and every permitted occupied part W.
    if n<=7:
        for S in masks:
            z=t=0
            for W in subsets(S):
                if edges[W]:
                    continue
                D=S|neighbors[W]
                E=full^D
                need(bits[E]-edges[E]==1+degree[D]-bits[D]-edges[D],
                     "surviving components")
                need(A[E]>=A[full]-bits[D],"independence loss")
                z+=weights[W]*Z[E]
                t+=weights[W]*(bits[W]*Z[E]+T[E])
                out["conditional_states"]+=1
            need(z==Z[full] and t==T[full],"conditional partition")

    # For a leaf-rooted tree, find a branching cut with nonbranching children.
    choices=[v for v,kids in enumerate(children)
             if sum(bool(children[w]) for w in kids)>=2]
    if len(children[0])!=1 or not choices:
        return
    v=choices[-1]  # preorder, so no descendant can be in choices
    d=max(2,max(map(len,children)))
    C=full^below[v]
    u=parent[v]
    vacancy=C^(1<<u)
    side=below[v]
    side0=side^(1<<v)

    def core_mean(z0,z1):
        return F(T[C]*z0+T[vacancy]*z1,Z[C]*z0+Z[vacancy]*z1)

    z0=Z[side0]
    z1=Z[side]-z0
    old=core_mean(z0,z1)
    need(old==F(sum(bits[a&C]*w for a,w in enumerate(weights)),Z[full]),
         "old core mean")
    positive=T[C]*Z[vacancy]>=T[vacancy]*Z[C]
    for exterior in (0,L):
        # Count the two root states along the replacement's spine. Each
        # leaf group contributes (1+L)^j if its common parent is vacant.
        x,y=1,exterior
        for leaves in (d-1,0,d-1,0):
            x,y=(x+y)*(1+L)**leaves,L*x
        low0,low1=(x+y)*(1+L)**(d-1),L*x
        need(low1*z0<low0*z1 and z1*x<z0*y,"two-sided replacement odds")
        high=core_mean(x,y)
        low=core_mean(low0,low1)
        good,bad=(high,low) if positive else (low,high)
        need(good<=old<=bad,"replacement direction")
        if good<old<bad:
            out["higher" if positive else "lower"]+=1


def main():
    out=dict(hubs=0,conditional_states=0,higher=0,lower=0)
    shapes={()}
    for count in (1,1,2,4,9,20,48,115,286):
        need(len(shapes)==count,"rooted shapes")
        for tree in shapes:
            for L in (1,78,127):
                check(tree,L,out)
        if count!=286:
            shapes={u for t in shapes for u in extend(t)}
    need(out["higher"]>0 and out["lower"]>0,"both wrong-direction controls")
    print(json.dumps(out))


if __name__=="__main__":
    main()
