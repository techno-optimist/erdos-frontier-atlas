"""Corrected second derivative of 3 log(qZ2/2) - log(Z1)."""
from fractions import Fraction as Q
from math import factorial
import runpy
from pathlib import Path


src=runpy.run_path(str(Path(__file__).resolve().parent.parent/'ratio'/'exterior.py'))
S=src['S']
COS=(-42718,-7462,-28404,14977,-26389,32337,-22695,20862,-2538,13131,-9609,20617,)
def need(ok):
    if not ok:
        raise ValueError("log check failed")


def test(a,b):
    q,qd,d=src['center'](a,b)
    if d*64>S:
        return False
    pair=[src['branch'](a,b,q,qd,d,second,False) for second in (True,False)]
    if any(isinstance(z,str) for z in pair):
        return False
    (_,Y,_,_,y2),(_,X,_,_,x2)=[z[:5] for z in pair]
    c=[Q((3*y[0]-x[0])*j*(j-1)*S,d*d) for j,(x,y) in enumerate(zip(X,Y)) if j>=2]
    err=(x2+3*y2)*Q(S*S,d*d)
    return src["corrected"](c,err,q,qd,d,COS,10000)

def cover(a,b,level=0):
    if test(a,b):
        return 1
    need(level<18)
    c=(a+b)/2
    return cover(a,c,level+1)+cover(c,b,level+1)



def finite():
    helper=runpy.run_path(str(Path(__file__).with_name("controls.py")))
    def log(g):
        terms=[Q(0)]
        for n in range(1,len(g)):
            terms.append(g[n]-sum(j*terms[j]*g[n-j] for j in range(1,n))/Q(n))
        return terms
    A=log(helper['lagrange'](1,len(COS)))
    B=[-t for t in log(helper['lagrange'](2,len(COS)))]
    L=[a-b for a,b in zip(A,B)]
    need(3*B[1]==A[1] and all(3*b>a for a,b in zip(A[2:],B[2:])))
    def mul(a,b):
        c=[Q(0)]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                c[i+j]+=x*y
        return c
    need(A[1:7]==[Q(1,2),Q(3,8),Q(1,4),Q(41,192),Q(13,80),Q(85,576)])
    need(L[1:7]==[Q(1,3),Q(1,12),Q(11,162),Q(35,2592),Q(47,1080),Q(-407,116640)])
    need(-A[6]/L[6]==Q(34425,814))
    U=A[:11]
    V=L[:11]
    for a in [U,V]:
        for b in [U,V]:
            w=mul(a,b)
            need(min(w[2:])>0)
            for c in [U,V]:
                need(min(mul(w,c)[3:])>0)
    need(Q(13,32)**6*sum(map(abs,COS))<10000)
    print("finite endpoint and polynomial products passed",flush=True)

def main():
    finite()
    knots=src['KNOTS']
    total=0
    for (a,_),(b,_) in zip(knots,knots[1:]):
        n=cover(Q(a),Q(b))
        print('log',a,b,n,flush=True)
        total+=n
    print('PASS cone corrected inequality',total,flush=True)


if __name__=='__main__':
    main()
