"""Wide ternary comparison. See wide.md for the analytic reductions."""
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path
import json

HERE=Path(__file__).resolve().parent
L=Q(78)
C4=Q(".8967")
C=Q(".8892")
TABLE4=(
    (-421897,-317565,-213933,-111001,-8769,4255,4688,4422,3455,1788,-579,-3645,-7412),
    (7255295,7751207,7222534,6629042,5949168,5268594,4587320,3901297,3214575,2335912,1412970,184502,-1282704),
    (-438422,-177049,46733,195944,213973,223456,173057,121958,70159,17660,-35539,-89438,-183670),
    (632592,24309,-722245,-1533215,-2344885,-3157255,-3970324,-4784094,-5715812,-6997039,-8373477,-10448716,-14567530),
)
TABLE=(
    (
        1375064,1489686,1512997,1510192,1507367,1477129,1446872,
        1415361,1383831,1352281,1320711,1289120,1257510,1225880,
        1194229,1162559,1130869,1048996,967103,885190,800585,
        715959,631313,546647,461961,377255,292529,207783,
        123017,38231,-46575,-131400,-1958205,
    ),
    (
        1375064,1489686,1604288,1583803,1557773,1531722,1505652,
        1479561,1453451,1427320,1401170,1374999,1348809,1322598,
        1296368,1263550,1219249,1171948,1104876,1037785,970673,
        903542,836390,769219,702028,634816,567585,500333,
        433062,365770,298459,189787,81095,
    ),
    (
        1894,-32245,-74162,-121173,-169071,-219789,-272617,
        -325465,-379033,-435150,-495177,-556467,-619235,-682022,
        -751722,-821443,-891183,-968356,-1053830,-1139325,-1224839,
        -1322666,-1420513,-1531975,-1646693,-1783937,-1921201,-2123978,
        -2327656,-2720879,-8480566,-14240273,-20000000,
    ),
    (
        5080,-30141,-65382,-100644,-135926,-171228,-215502,
        -265321,-315160,-365019,-416111,-467222,-518354,-569505,
        -620677,-674036,-769616,-865216,-967731,-1076166,-1190073,
        -1304020,-1417988,-1531975,-1646693,-1783937,-1921201,-2123978,
        -2327656,-2621458,-3050118,-3797582,-7569967,
    ),
)


def need(ok,why):
    if not ok:
        raise ArithmeticError(why)


def unrestricted():
    mean=run_path(str(HERE/"fraction.py"))["mean"]
    mean.__globals__.update(TABLE=TABLE,L=L,GOAL=C)
    return mean()


def degree_four():
    check=run_path(str(HERE/"binary.py"))["check"]
    pair=check.__globals__["pair"]
    log_pair=check.__globals__["log_pair"]
    N=12
    q=L/(1+L)
    low=1+L/(1+L)**3
    high=1+L
    a,A=log_pair(low)
    b,B=log_pair(high)
    check.__globals__.update(rows=TABLE4,L=L,goal=C4,N=N,q=q,
                             a=a,A=A,b=b,B=B,gap=b-A)
    need(len(TABLE4)==4 and q>C4 and b>A,"table parameters")
    for r in TABLE4:
        need(len(r)==N+1 and all(type(k) is int for k in r),"knots")
        need(all(2*y>=x+z for x,y,z in zip(r,r[1:],r[2:])),"concavity")
    calls=[]
    for i in range(N+1):
        X=q*i/N
        need(q*(1-X)-C4>=pair(1,X)[1],"leaf")
        for j in (0,1):
            for k in (1,2,3):
                calls.append(check(X,1-j,[(j,Q(1,k),low)]*k,low**k,high**k))
        for k in (2,3):
            for j in range(k):
                z=low**(k-1-j)*high**j
                for mask in range(1<<k):
                    gains=[(mask>>u)&1 for u in range(k)]
                    if min(gains)==max(gains):
                        continue
                    fixed=[(g,Q(0),Q(u>=k-1-j)) for u,g in enumerate(gains[:-1])]
                    moving=[(gains[-1],Q(1),z*low)]
                    calls.append(check(X,0,fixed+moving,z*low,z*high))
    regular=sum(n for n,_ in calls)
    for j in (0,1):
        calls.append(check(Q(0),1-j,[(j,Q(1),low)],low,high,True))
    return regular,sum(n for n,_ in calls)-regular,max(d for _,d in calls)


DECO={
    4:[(),(0,),(1,),(2,),(1,1,3),(1,1,1),(5,),(1,1,6),(4,7),(5,7),
       (8,8,9),(10,10,10),(11,11),(12,12,12),(13,13),(14,14,14),
       (15,15,15),(16,16,16)],
    5:[(),(0,),(1,1,1,1),(2,2),(1,3,3,3),(3,3,3,3),(4,5,4,4),
       (6,6),(7,7,7,7),(8,8,8,8),(9,9,9,9)],
    6:[()]+[(i,)*k for i,k in enumerate((1,5,3,4,5,2,5,5))],
}


def decorations():
    module=run_path(str(HERE.parent/"curvature"/"shift.py"))
    lam=module["terminal"](3)[0]
    one=module["ONE"]
    zero=module["Ball"](0)
    out={}
    for d,labels in DECO.items():
        nodes=[]
        for j,ids in enumerate(labels):
            need(len(ids)<d and all(0<=i<j for i in ids),"tree degree")
            odds=lam
            mu=zero
            delta=one
            n,alpha,g=1,0,1
            for i in ids:
                vac,m,x,s,a,b=nodes[i]
                odds,mu,delta=odds*vac,mu+m,delta-x
                n,alpha,g=n+s,alpha+a,g*(1-b)
            vac=(one+odds).inv()
            x=(one-vac)*delta
            nodes.append((vac,mu+x,x,n,alpha+g,g))
        _,m,x,s,a,_=nodes[-1]
        h=max(m.bounds()[1],(m+one-x).bounds()[1])/a
        goal={4:Q(".896025"),5:Q(".888580"),6:Q(".885503")}
        need(h<goal[d],"decorated ratio")
        out[d]=(s,a,int(h*10**9)+1)
    return out


base=run_path(str(HERE/"cubic.py"))
I,ln,log_one,interval_test=(base[k] for k in ("I","ln","log_one","interval_test"))


def prove(p):
    h0=ln(1/(1-p))
    H0=3*h0
    s=ln(I(3))/ln(1/p)
    lam=p/(1-p).square().square()
    c=(s*(1-p)/p-1/(p*H0)-1/h0)/(3+1/p)
    D,E=Q('0.14'),Q('0.108')
    U=(3-s)/(3*p.square())
    V=(s-2)/(3*p.square()*p)
    need(2<s.lo and s.hi<3,"power range")
    need(55<lam.lo and lam.hi<79,"activity")
    need(-Q('.02')<c.lo and c.hi<Q('.02'),"slope")
    need(3<H0.lo and H0.hi<4,"log bracket")
    need((U+V/100).hi<Q('.25'),"small polynomial")
    need(log_one(Q(7900)).lo>8 and log_one(Q(7900)).hi<9,"tail log")
    need((1+3*c*I(-Q(4,3),0)-E*I(-Q(4,3),0).square()).lo>Q('.70'),"small Q")
    need(h0.hi<Q(4,3),"small argument")
    need((12*D*(1-c*H0+D*H0.square())-(2*c-4*D*H0).square()).lo>0,"monotonicity")

    # Negative discriminants for parts m=1,2,4 (the last handles all m>=4).
    for m in (1,2,4):
        margin=(4*D*E*h0.square()-c.square())*(m-3)**2+4*c*h0*(m-3)*(3*m*D+E)
        need(margin.lo>0,"degree margins")

    def f(y):
        return y*(1+c*(y-H0)+D*(y-H0).square())

    def outer(l,r):
        t=I(l,r)
        h=ln(1/(1-t))
        H=log_one(max(1,lam.hi*(1-l)/l))
        P=h*(1+3*c*(h-h0)-E*(h-h0).square())
        return (P-r*r*(U+V*r)*f(H)).lo

    def middle(l,r):
        t=I(l,r)
        h=ln(1/(1-t))
        H=ln(lam*(1-t)/t)
        slope=1+3*c*(2*h-h0)-E*(h-h0)*(3*h-h0)
        curve=6*c-E*(6*h-4*h0)
        first=1+c*(2*H-H0)+D*(H-H0)*(3*H-H0)
        second=2*c+D*(6*H-4*H0)
        return (slope+curve-(2*U+6*V*t)*(1-t).square()*f(H)
                +(U*(3-2*t)+V*t*(5-4*t))*first-(U+V*t)*second).lo

    cuts=[Q("0.01"),Q("0.58"),Q("0.82"),lam.hi/(1+lam.hi)]
    return [interval_test(fn,l,r) for fn,l,r in zip((outer,middle,outer),cuts,cuts[1:])]


def cells():
    for j in range(66869,69300,50):
        yield j,min(j+50,69300)


def powers():
    p=I(".66869",".693")
    need(p.hi/(1-p.hi)**4>L,"activity")
    beta=1-ln(1/p)/ln(I(3))
    need(Q(".63368")<beta.lo<=beta.hi<Q(".6662"),"exponents")
    counts=[prove(I(Q(l,100000),Q(r,100000))) for l,r in cells()]
    return len(counts),[sum(x) for x in zip(*counts)]


def curvature():
    module=run_path(str(HERE/"arc.py"))
    B,S,zero,evaluator=(module[k] for k in ("B","S","zero","evaluator"))
    n=64
    count=0
    for l,r in cells():
        calc=evaluator(B.span(l,r,10**5))
        vals=[zero,zero,zero]
        for k in range(n*8):
            x=calc(B.span(k,k+1,n))
            vals=[a+b for a,b in zip(vals,x[:3])]
            if k>=246:
                need(x[-1]*200**2<41**2*S*S,"seed modulus")
            count+=1
        a,b,d=[x.times(1,n) for x in vals]
        need(5*a.maxabs()<16*S and 5*b.maxabs()<11*S,"value and slope")
        need(5*(d.m-d.w)>2*S,"curvature slope")
    upper=Q("2.08")
    w=Q(".205")**12
    need(3*Q(".693")<upper and Q(246,n)*upper<8,"annulus")
    err=Q(2,10**5)
    need(upper**3*w<Q(1,2) and 2*(8*upper)**3*w/3<err,"tails")
    for h in (Q(0),Q(".02431")):
        need(Q(".54106")-2*err-Q("3.2")*h>Q(".46"),"density")
        need(Q(".46")*(Q(".000352")-2*err+Q(".4")*h)>
             (Q(".01087")+2*err+Q("2.2")*h)**2,"sign")
    return count


if __name__=="__main__":
    print(json.dumps({"all_forests":unrestricted(),"degree_four":degree_four(),
                      "decorations":decorations(),"powers":powers(),
                      "curvature":curvature()}))
