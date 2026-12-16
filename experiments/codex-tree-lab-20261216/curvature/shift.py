"""Off-center curvature certificates. Use Python 3.9+ and the adjacent moments.py."""
from pathlib import Path
from fractions import Fraction as F
import runpy
import json

M = runpy.run_path(str(Path(__file__).resolve().with_name("moments.py")))
Ball, ONE, Z, K, T, dot, require = (M[x] for x in ("Ball", "ONE", "Z", "K", "T", "dot", "require"))
PARENTS = {
    2: [0,1,2,2,4,1,6,7,8,8,7,11,11,13],
    3: [0,1,2,3,4,4,6,7,6,9,10,11,12,13],
}
SHIFT = {2: F(-11,250), 3: F(-73,500)}
LABELS = [(),(0,),(1,1),(2,),(3,3),(4,4),(5,5),(6,),(7,5),
          (8,6),(9,5),(6,10),(11,11),(12,12),(13,13),(14,2),(14,14),(15,16)]
RADIAL = [1,6,4,3,4,2,6,2,6,4]


def terminal(d):
    parent = PARENTS[d]
    n = len(parent)+1
    require(n==15 and all(0<=j<i for i,j in enumerate(parent,1)), "parent list")
    require(max(parent.count(i) for i in range(n))<=2, "terminal degree")
    rows = [[0]*(n+1), [0]*(n+1)]
    for s in range(1<<n):
        if all(not ((s>>i)&(s>>j)&1) for i,j in enumerate(parent,1)):
            rows[s&1][bin(s).count('1')] += 1
    require(all(row[i] for row in rows for i in (1,2)), "lattice span")
    def sign(k):
        # The activity k/Z has a power-of-two denominator. Homogenize both
        # partition functions to degree n with that denominator.
        f,g = [sum(c * k**j * Z**(n-j) for j,c in enumerate(row) if c)
               for row in rows]
        return Z*g*(g+f)**d-k*f**(d+1)
    a = 72 if d==2 else 55
    lo,hi = a*Z,(a+1)*Z
    require(sign(lo)>0>sign(hi), "initial bracket")
    while hi-lo>1:
        k = (lo+hi)//2
        if sign(k)>=0:
            lo=k
        else:
            hi=k
    lam = Ball(lo,1)
    require(sign(lo-1)>0>sign(lo+1), "root")
    require(lam.within("72.9401052","72.9401053") if d==2 else
            lam.within("55.5011823","55.5011824"), "activity")
    vals=[]
    for row in rows:
        z,w,power=Ball(0),Ball(0),ONE
        for j,c in enumerate(row):
            z,w,power = z+power.times(c), w+power.times(j*c), power*lam
        vals.append((z,w*z.inv()))
    (f,u),(g,v) = vals
    p=g*(f+g).inv()
    a=p.times(d)
    q=p*(ONE+p).inv()
    C=v-u-(ONE+a).inv()
    require(C.within("-.335","-.334") if d==2 else C.within("-.329","-.327"),
            "negative projection")
    require(a.within("1.5594254","1.5594255") if d==2 else a.within("2.0060779","2.0060780"),
            "scale")
    require(d==2 or p.within(".66869",".66870"), "ternary parameter")
    require(a.bounds()[0]**1000 > d**(640 if d==2 else 633), "length exponent")
    return lam,p,q,a,C


def decoration(lam,d):
    instruction = LABELS if d==2 else [()]+[(i,)*k for i,k in enumerate(RADIAL)]
    nodes=[]
    for j,ids in enumerate(instruction):
        require(len(ids)<=(2 if d==2 else 6) and all(0<=i<j for i in ids), "decoration degree")
        r=lam
        mu=Ball(0)
        delta=ONE
        alpha=0
        gain=1
        order=1
        for i in ids:
            vac,m,x,h,b,n=nodes[i]
            r,mu,delta=r*vac, mu+m, delta-x
            alpha+=h
            gain*=1-b
            order+=n
        vac=(ONE+r).inv()
        x=(ONE-vac)*delta
        nodes.append((vac, mu+x, x, alpha+gain, gain, order))
    _,m,x,h,b,n=nodes[-1]
    require(h==(2827 if d==2 else 196153) and b==1, "decoration rank")
    require(x.within(".329",".330") if d==2 else x.within(".026",".027"), "bridge sign")
    require(n==(5405 if d==2 else 369581), "decoration order")
    ratio=(m+ONE-x).times(1,h)
    require(ratio.within(".91194",".911942") if d==2 else ratio.within(".882747",".882748"), "rank")
    return n,m,x,ratio


def sign_test(d,p,q,a,shift):
    require(T==8 and K==800, "series dimensions")
    X,Y,U=M['series'](d,p,q,a)
    phase=[ONE]
    for k in range(1,K+1):
        phase.append(phase[-1].times(-T*shift.numerator, k*shift.denominator))
    V=[dot(U,phase,k) for k in range(K+1)]
    bound=F(215 if d==2 else 341,1000)
    require((a*p-ONE).bounds()[0]>bound, "moment bound")
    exponent=(d+1)*(12+F(18)/bound)+12*abs(shift)
    require(exponent<290 and 2*F(11,4)**290*F(2,3)**(K+1)<F(1,10**12), "series tail")
    first=104 if d==2 else 120
    s=2 if d==2 else 1
    upper=F(156 if d==2 else 201,100)
    require(a.within(1,upper) and F(first,32)*upper**s<T, "seed annulus")
    for j in range(first,257):
        for row in (X,Y):
            x,y=M['evaluate'](row,j)
            require((x*x+y*y).bounds()[1]<F(13,100)**2, "seed mesh")
    require(F(13,100)+F(2,64)+F(1,10**12)<F(17,100), "mesh extension")
    w=F(17,100)**((d+1)*d**s)
    require(upper**3*w<F(1,2), "integral shells")
    err=2*(upper*T)**3*w/3+F(T**3,10**12)
    require(err<F(1,300000), "integral error")
    vals=[]
    for j in range(3):
        y=Ball(0)
        for k in range(j%2,K+1,2):
            sign=1 if (k-j)%4==0 else -1
            y+=V[k].times(sign*T**(j+1), k+j+1)
        vals.append(y+Ball(0,int(err*Z)+1))
    f,g,h=vals
    det=f*h-g*g
    require(det.bounds()[0]>F(1,20000), "positive curvature")
    if d==2:
        require(f.within(".60928",".60929") and g.within(".00322",".00323")
                and h.within(".000235",".000237") and det.within(".000132",".000135"),
                "binary derivatives")
    else:
        require(f.within(".54106",".54107") and g.within(".01086",".01087")
                and h.within(".000352",".000356") and det.within(".000072",".000075"),
                "ternary derivatives")
    return vals+[det]


def report(d):
    lam,p,q,a,C=terminal(d)
    n,m,x,ratio=decoration(lam,d)
    integrals=sign_test(d,p,q,a,SHIFT[d])
    def enclosure(v):
        u,w=v.bounds()
        return [(u*10**8)//1,-((-w*10**8)//1)]
    return {"order":n, "times_1e8":dict(zip(
        ["lambda","p","a","C","mean","x","rank_bound","pi_f","pi_g","pi_h","det"],
        map(enclosure,[lam,p,a,C,m,x,ratio]+integrals)))}


if __name__=="__main__":
    print(json.dumps({d:report(d) for d in (2,3)}))
