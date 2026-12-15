"""Binary bounds for the marked-copy argument. No floating-point decisions."""
from pathlib import Path
from runpy import run_path
from fractions import Fraction as Q

lib = run_path(str(Path(__file__).with_name('nearest.py')))
mu,theta,half,three,seven,check,lower,upper,scale,phi,tangent = (
    lib[k] for k in ('MU','THETA','HALF','THREE','SEVEN','check','lower',
                     'upper','scale','entropy','tangent'))

t,r,p = map(Q,('.35995640','.17340442','.56168385'))
y = Q('.562')
beta = Q('.8842926')
base = Q('1.84586')


def slope(x):
    return [(1,1-x),(-1,x)]


def cross(x,b,z):
    return [(-x,z),(x-b,1-z)]


def pinned(x,d,mark=p):
    q = 2*r*(1-t)
    u = (1-t+q)/2
    a = t*p
    z = a/(t-q/2)
    check(all(0<w<1 for w in (q,u,a,z,mark)))
    start,change = tangent(r)
    return (cross(1-x+d,2,u)+cross(d,1,q)
            +scale(three,cross(x*mark,1,a))
            +scale(-seven*x,phi(mark))
            +scale(2,cross(x*mark,x-d/2,z))
            +scale(1-x,start)+scale(d/2,change))


def args(x):
    return (1-x*x)/2,(1-x+2*x*x)/2,(1-x)/2


def line(x,b=t,left=True):
    u,z,a0 = args(b)
    value = scale(2,phi(u))+phi(z)
    change = scale(-2*b,slope(u))+scale(2*b-half,slope(z))
    if left:
        value += scale(half-b,phi(a0))
        change += scale(-1,phi(a0))+scale((b-half)/2,slope(a0))
    return value+scale(x-b,change)


def margin(x,d,mix=mu,mark=p):
    return ([(seven*theta,Q(2))]
            +scale(mix-1,pinned(x,d,mark))+scale(-mix,line(x)))


def main():
    check(0<mu<1 and 0<t<half<y<1 and 0<r<half)
    start,change=tangent(r)
    check(lower(start+change)>Q('.4'))
    u,z,a0 = args(t)
    left = Q(3,4)+t/2-Q(25,48)+lower(
        slope(u)+scale(-1,slope(z))+scale(-half,slope(a0)))
    right = [lower(line(x)+scale(-1,line(x,y,False))) for x in (half,Q(1))]
    check(left>0 and min(right)>0)
    print("Independent tangent margins in millionths",
          [int(x*10**6) for x in [left]+right])
    corners=[(x,d) for x in (Q(0),Q(1)) for d in (Q(0),Q(1))]
    gaps=[lower(margin(x,d)) for x,d in corners]
    check(min(gaps)>Q(1,10**7))
    print("Four binary margins in billionths",[int(x*10**9) for x in gaps])
    check(theta<beta and lower([(1,base),(-beta,2)])>0)
    check(upper([(theta,2)])<Q('0.612945'))
    for changed in ({'mix':Q('.05')},{'mark':Q('.56')}):
        check(min(upper(margin(x,d,**changed)) for x,d in corners)<0)
    print("PASS base, exponent, false mixture and damaged mark")


if __name__=='__main__':
    main()
