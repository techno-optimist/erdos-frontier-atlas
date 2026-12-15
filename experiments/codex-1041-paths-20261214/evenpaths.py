"""Neutral patterns in degrees 14 and 16, plus a finite gain above 0.0007. Python 3.9+."""
from fractions import Fraction as F
from math import comb

def check(cond):
    if not cond:
        raise ArithmeticError("failed bound")

def c(x, y=0):
    return F(x), F(y)

def add(a,b):
    return a[0]+b[0], a[1]+b[1]

def mul(a,b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]

def scale(a,k):
    return (a[0]*k,a[1]*k)

def low(a):
    return max(abs(a[0]),abs(a[1]))

def high(a):
    return abs(a[0])+abs(a[1])

def horner(P,a,d):
    # Expansion of P(a+td) in powers of t.
    out=[P[-1]]
    for coefficient in reversed(P[:-1]):
        out=[add(z,w) for z,w in zip([coefficient]+[mul(d,t) for t in out],
                                    [mul(a,t) for t in out]+[c(0)])]
    return out

def certify(polys,amount,depth=12):
    # At every t in [0,amount], some polynomial in the list is positive.
    # Convert each to the Bernstein basis on this interval and clear denominators.
    from math import lcm
    def row(P):
        n=len(P)-1
        p=[v*amount**j/comb(n,j) for j,v in enumerate(P)]
        r=[sum(comb(k,j)*p[j] for j in range(k+1)) for k in range(n+1)]
        d=lcm(*(v.denominator for v in r))
        return [int(v*d) for v in r]
    def half(r):
        n=len(r)-1
        a,b=[],[]
        while r:
            a.append(r[0]<<n)
            b.append(r[-1]<<n)
            r=[x+y for x,y in zip(r,r[1:])]
            n-=1
        return a,b[::-1]
    def visit(rows,i):
        if any(min(r)>0 for r in rows):return 1
        check(i>0)
        return sum(visit(part,i-1) for part in zip(*(half(r) for r in rows)))
    return visit([row(P) for P in polys],depth)

# a holds low coefficients times 10^14.
# b holds critical centers times 10^11, with the joined pair last.
N14 = {'a': [(-120601, 912115040001),
       (937184, -7588544820725),
       (5026484, -62141624495093),
       (5225014, -167925307086446),
       (-3162220, -206124665518054),
       (-6431396, -100000000000000),
       (0, 0)],
 'b': [(-52830048184, 17323),
       (-49463602904, 26548285422),
       (-49463599941, -26548285964),
       (-47364645318, -21953),
       (-40926019260, 73017586236),
       (-40926018353, -73017583788),
       (3882942944, 73),
       (18506212944, -95512109986),
       (18506213505, 95512111292),
       (80604222631, -66222383602),
       (80604223274, 66222383828),
       (106542172778, -106),
       (-27672054116, 1227)]}

N16 = {'a': [(136043, -686157037630),
       (942726, -4887923659898),
       (-6826131, 47719549598367),
       (12290637, -158371375133069),
       (-5146057, 271657964233540),
       (-9401050, -250182660271096),
       (10119669, 100000000000000),
       (0, 0)],
 'b': [(-109982907158, 136),
       (-89012554981, -61118857899),
       (-89012554144, 61118857676),
       (-36290243608, -95000856299),
       (-36290242669, 95000854806),
       (-4088123766, -85),
       (21911586215, 87262546248),
       (21911586551, -87262549232),
       (44933722344, 30619),
       (46968797918, 42126743776),
       (46968803104, -42126743038),
       (49991572880, -15484),
       (51899203781, 34392018018),
       (51899205522, -34392024203),
       (28192148012, -5038)]}

E16 = {'a': [(50769133254, -754276718191),
       (901181758856, -4663241608764),
       (-5186061957971, 47442977450660),
       (8955085673345, -158222915259422),
       (-3675392989419, 271657964233368),
       (-6732506215686, -250044651110610),
       (7411540760238, 100003301157350),
       (-292042865278, 292042865278)],
 'b': [(-109969943445, 104255242),
       (-89322162033, -61198988902),
       (-88694504264, 61025166756),
       (-36617484628, -95544734424),
       (-35953925130, 94453608961),
       (-4409308987, 237799134),
       (21800337758, 86173225727),
       (22050364167, -88238040011),
       (44885250319, 42631499434),
       (45469581938, 11874072274),
       (48236651195, -42305737919),
       (51239240795, -3741749151),
       (51394337622, 31426475609),
       (52765553204, -35576749391),
       (27126011489, -1320103338)]}

# Directions in the T plane, rounded at 8 decimal places.
D14 = [c('.53203208','-.84672420'), c('-.11196448','.99371221')]
D16 = [c('-.09801714','-.99518473'), c('-.63439328','.77301045')]

def norm2(z):
    return z[0]**2+z[1]**2

def critical(Q,centers,finite):
    delta=F('1e-8')
    n=len(Q)-1
    check(len(centers)==n-1)
    for i,b in enumerate(centers):
        check(all(low(add(b,scale(u,-1)))>2*delta for u in centers[:i]))
        e=horner(Q,b,c(1))
        check(high(e[1])+sum(k*high(e[k])*delta**(k-1) for k in range(3,n+1))
              <2*low(e[2])*delta)
        err=sum(high(e[k])*delta**k for k in range(1,n+1))
        x,y=e[0]
        if i<n-2:
            check(x+err<(-F('9e-10') if finite else -F('9e-12')))
        elif finite:
            check(F('.000176')<x-err and x+err<F('.000177'))
            check(F('-.0014709')<y-err and y+err<F('-.0014707'))
        else:
            check(F('2e-10')<x-err and x+err<F('4e-10'))
            r=F('.001')
            tail=sum(high(e[k])*(r+delta)**k for k in range(1,n+1) if k!=2)
            check(low(e[2])*(r-delta)**2>err+tail+F('1e-9'))
            check(abs(y)-err>F('.001'))
            check(low(b)-delta>F('.25') and high(b)+delta<F('.3'))

def polygon(Q,points,s):
    leaves=[]
    for a,b in zip(points,points[1:]):
        P=horner(Q,a,add(b,scale(a,-1)))
        vals=[2*z[0] for z in P]
        if s:
            vals+=[F(0)]*(len(Q)-1)
            for i,(x,y) in enumerate(P):
                for j,(u,v) in enumerate(P):
                    vals[i+j]-=s**(len(Q)-1)*(x*u+y*v)
        leaves.append(certify([vals],F(1)))
    return leaves

def directions(Q,dirs):
    n=len(Q)-1
    rad=F('1e-6')
    check(low(add(dirs[0],scale(dirs[1],-1)))>1)
    for d in dirs:
        v=horner([c(-1)]+[c(0)]*(n-1)+[c(0,1)],d,c(1))
        check(high(v[0])+sum(high(v[j])*rad**j for j in range(2,n+1))
              <low(v[1])*rad)
        check(high(v[0])<F('1e-5') and norm2(d)<F('1.00001')**2)
    check(sum(high(Q[k])*F('1.00002')**k*F('1.8')**(k-n)
              for k in range(1,n))<F('.09'))
    check(F('1e-5')+n*rad*F('1.00002')**(n-1)<F('.01'))

def rectangle(Q,dirs,s):
    left,right=F('.182'),F('.44')
    bottom,top=F('-.065'),F('.13')
    corners=[c(left,bottom),c(left,top),c(right,top),c(right,bottom)]
    check(max(map(norm2,corners))<F('.25'))
    edges=[]
    for a,b in zip(corners,corners[1:]+corners[:1]):
        x,y=zip(*horner(Q,a,add(b,scale(a,-1))))
        def outside(t,lo,hi):
            return [[lo-t[0]]+[-v for v in t[1:]],[t[0]-hi]+list(t[1:])]
        edges.append(certify(outside(x,F('-.000001'),F('.000178'))+
                             outside(y,F('-.001471'),F('-.001470')),F(1)))
    rho=1-F('1e-49')
    check(rho**(-16)<1+F('1e-47')<1+s**16*F('9e-10'))
    check((F('1e-47')+F('.000177')*s**16)/(1-F('.000177')*s**16)<F('.0001771')*s**16)
    error=2*sum(high(Q[k])*s**(16-k) for k in range(1,9))*F('1.01')**15
    check(error<F('1e-18'))
    for r in (F('1e-8'),F('2e-8')):
        check(error+sum(comb(16,k)*r**k for k in range(2,17))<16*r)
    check((1+F('.01'))**16-1+error<1)
    x,y=add(*dirs)
    check(x<0 and y<0)
    check(rho*(2-s*(x*left+y*bottom+F('.000002')))>F('2.0007'))
    print('E16 edge counts',edges,'path length exceeds 2.0007')

def run(name,data,dirs,bends):
    finite=(name=='E16')
    s=F('.006') if finite else F(0)
    a=[c(0)]+[scale(c(x,y),F('1e-14')) for x,y in data['a']]
    n=2*(len(a)-1)
    check(len(dirs)==len(bends)==2)
    check(a[-1][0]+a[-1][1]==0)
    if not finite:check(a[-1]==c(0))
    Q=a+[scale(c(-a[k][1],-a[k][0]),s**(n-2*k)) for k in reversed(range(1,n//2))]+[c(0,1)]
    B=[scale(c(x,y),F('1e-11')) for x,y in data['b']]
    critical(Q,B,finite)
    directions(Q,dirs)
    leaves=[polygon(Q,[B[-1]]+pieces+[scale(d,F('1.8'))],s) for d,pieces in zip(dirs,bends)]
    print(name,'critical points and directions pass, polygon counts',leaves)
    if finite:
        check(low(add(B[-1],c('-.27','.01')))<F('.01'))
        rectangle(Q,dirs,s)
    else:
        x,y=add(*dirs)
        a,b=B[-1]
        check(-(a*x+b*y)-F('.000002') >
              (abs(a)+abs(b)+F('2e-8'))*(F('.41') if n==14 else F('.72')))
        check(norm2(c(x,y))<(F('.49') if n==14 else F('.99'))**2)

if __name__=='__main__':
    run('N14',N14,D14,[[],[c('-.281','.3346')]])
    run('N16',N16,D16,[[c('.2823','-.2991'),c('-.1632','-1.6439')],[]])
    run('E16',E16,D16,[[],[]])
