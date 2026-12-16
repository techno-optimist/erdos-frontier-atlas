"""Small exact tests of the variance cut and conditional splitting argument."""
from fractions import Fraction as F
from itertools import product
import json


def law(edges, vertices, activity):
    out=[0]*(len(vertices)+1)
    allowed=sum(1<<v for v in vertices)
    sub=allowed
    while True:
        if not any(sub&mask==mask for mask in edges):
            k=bin(sub).count("1")
            out[k]+=activity**k
        if not sub:
            return out
        sub=(sub-1)&allowed


def variance(weights):
    Z=sum(weights)
    a=sum(i*x for i,x in enumerate(weights))
    b=sum(i*i*x for i,x in enumerate(weights))
    return F(b,Z)-F(a,Z)**2


def convolve(P,Q):
    out=[0]*(len(P)+len(Q)-1)
    for i,x in enumerate(P):
        for j,y in enumerate(Q):
            out[i+j]+=x*y
    return out


def check(parent,L):
    n=len(parent)
    nodes=set(range(n))
    edges=[(1<<v)+(1<<p) for v,p in enumerate(parent) if p>=0]
    V=variance(law(edges,nodes,L))
    children=[[w for w,p in enumerate(parent) if p==v] for v in range(n)]
    subtrees=[{v} for v in range(n)]
    S=[None]*n
    t=[None]*n
    D=[None]*n
    for v in reversed(range(n)):
        odds=F(L)
        D[v]=F(1)
        for w in children[v]:
            subtrees[v].update(subtrees[w])
            odds*=1-t[w]
            D[v]-=t[w]*D[w]
        t[v]=odds/(1+odds)
        S[v]=t[v]*D[v]**2+sum(S[w] for w in children[v])
    cuts=0
    for m in set([0]+S):
        upper={v for v in nodes if S[v]>m}
        leaves={v for v in upper if not any(w in upper for w in children[v])}
        Q=n+sum(t[v]*D[v]**2 for v in nodes-upper)
        # The row bound gives U_v^2 <= 2 + 2L sum U_w^2.
        need(m*len(leaves)<=(2*L+1)*Q, "leaf mass")
        for v in upper:
            need(bool(subtrees[v]&leaves),"antichain representative")
        cuts+=1

    best=F(0)
    for v in range(n):
        parts=[subtrees[w] for w in children[v]]
        if v:
            parts.append(nodes-subtrees[v])
        W=law(edges,nodes-{v},L)
        Vw=variance(W)
        variances=[]
        merged=[1]
        for side in parts:
            P=law(edges,side,L)
            variances.append(variance(P))
            merged=convolve(merged,P)
        need(merged==W and sum(variances)==Vw,"conditional factorization")
        need(Vw<=(1+L)*V,"conditional variance cost")
        for picked in product([0,1],repeat=len(parts)):
            a=sum(x*i for x,i in zip(variances,picked))
            best=max(best,min(a,Vw-a)/V)
    need(best>0,"no two-piece split in a tree of order >=3")
    return cuts,best


def need(ok,why):
    if not ok:
        raise ArithmeticError(why)


def main():
    cases=cuts=vertices=0
    smallest=F(1)
    for n in range(3,7):
        for body in product(*(range(i) for i in range(1,n))):
            for L in (1,16,80):
                c,b=check((-1,)+body,L)
                cuts+=c
                vertices+=n
                cases+=1
                smallest=min(smallest,b)
    print(json.dumps({"weighted_trees":cases,"cuts":cuts,"vertex_conditionings":vertices,
                      "smallest_best_variance_fraction":str(smallest)}))


if __name__=="__main__":
    main()
