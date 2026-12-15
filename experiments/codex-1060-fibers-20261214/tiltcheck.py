"""Cross-check order bias by conditional probability polynomials."""
from fractions import Fraction as F
from math import lcm


def verify(condition):
    if not condition:
        raise ArithmeticError("tilt check failed")


def log_bounds(x):
    u=(x-1)/(x+1)
    n=16
    c=2*sum(u**(2*j+1)/(2*j+1) for j in range(n))
    r=2*abs(u)**(2*n+1)/((2*n+1)*(1-u*u))
    return c-r,c+r


def budget(d,odd):
    u=d-(d%2)
    if odd:
        return 100*(d%2)+(max(50*u-240,70*u-492) if u>=10
                          else [0,200,18,0,200][u//2])
    return 100*(d%2)+55*max(0,u-4)


def base(odd):
    if odd:
        L,t,rho=F("1.15203"),F(1),F(".18")
        marks=[0,4,6]+list(range(10,42,2))
        E=(4,6)
        target=F(".141526")
    else:
        L,t,rho=F("1.082327"),F(".699525"),F(".112")
        marks=list(range(0,42,2))
        E=(2,4)
        target=F(".257791")
    print("odd",odd)
    lo,hi=log_bounds(L)
    verify(hi-log_bounds(t)[0]/2 < target)
    slack=[]
    upper=F(".950327") if odd else F(".982435")
    # Direct check after clearing all powers of L, using rational upper.
    power=2*rho
    verify(upper**power.denominator*L**power.numerator >= 1)
    for d in range(42):
        cost=sum((t**j if j!=2 else t+t*t-1)*L**(-(j//2))*
                 (upper if j in E else 1) for j in marks if j<=d)
        v=F(100*d-budget(d,odd),100)
        verify(cost**v.denominator <= L**v.numerator)
        if v:slack.append((float(v*lo-log_bounds(cost)[0]),d))
    print("local minimum log margins (display)",sorted(slack)[:5])
    for d in range(40,110):
        v=F(100*d-budget(d,odd),100)
        verify((L/(L-t*t))**v.denominator <= L**v.numerator)
    return rho


def extend(P,a):
    # Multiply by x+(1-x)*y^a, where x is the score of the receiver.
    Q={}
    for (i,j),v in P.items():
        for k,m,z in ((i+1,j,v),(i,j+a,v),(i+1,j+a,-v)):
            Q[k,m]=Q.get((k,m),0)+z
    return {h:v for h,v in Q.items() if v}


def distribution(P,h,J,c):
    # Integrate h_c(x) times each coefficient in y over the unit interval.
    M=lcm(*range(1,h+3))*c.denominator
    W=[M*(1-c)//(j+1)+2*M*c//(j+2) for j in range(h+1)]
    D=[0]*(J+1)
    for (i,u),v in P.items():
        D[u]+=W[i]*v
    verify(min(D)>=0 and sum(D)==M)
    verify(sum(i*d for i,d in enumerate(D)) == M*J*(F(1,2)-c/6))
    return D,M


def loss(c,odd):
    return (c*c/6+c**4/(60*(1-c*c)))/(F(".14") if odd else F(".079"))


def grouped(rho):
    statistics=[0,0,0]
    minimum=(10,None)
    def recurse(s,low,J,P,r):
        nonlocal minimum
        if 1<=r<=21:
            statistics[0]+=1
            h=len(s)
            uniform=distribution(P,h,J,F(0))
            tilted=None
            for v in range(8):
                tilt=(v<4 and r>=4 and F(".7")*(v+F(J,2))-F("4.92") < r*rho)
                if F(".7")*(v+F(J,2))-F("4.92") < r*rho:
                    statistics[1]+=1
                else:
                    statistics[2]+=1
                c=F(".4") if tilt else F(0)
                if tilt and tilted is None:
                    tilted=distribution(P,h,J,c)
                D,M=tilted if tilt else uniform
                E=F(sum(d*budget(v+i,True) for i,d in enumerate(D)),100*M)
                margin=E+J*c/6-loss(c,True)-r*rho
                verify(margin>=0)
                if margin<minimum[0]:
                    minimum=(margin,(s,v))
        for x in range(low,27-J):
            recurse(s+(x,),x,J+x,extend(P,x),r+x%2)
    recurse((),1,0,{(0,0):1},0)
    print("partitions, active and other",statistics,"minimum",minimum)


def parity(odd,rho):
    P={(0,0):1}
    minimum=(10,None)
    for r in range(1,81):
        P=extend(P,1)
        if odd and r<22:
            continue
        for m in (0,2):
            c=F(".18") if (not odd and m==0 and 4<=r<=8) else F(0)
            D,M=distribution(P,r,r,c)
            floorb=lambda u: (0 if u<8 else budget(u-u%2,True)) if odd else budget(u-u%2+m,False)
            B=F(sum(d*floorb(i) for i,d in enumerate(D)),100*M)
            margin=B+F(min(sum(D[0::2]),sum(D[1::2])),M)+c*r/6-loss(c,odd)-rho*r
            verify(margin>=0)
            if margin<minimum[0]:minimum=(margin,(m,r))
    print("rank minimum",minimum)


if __name__=="__main__":
    for odd in (False,True):
        rho=base(odd)
        parity(odd,rho)
        if odd: grouped(rho)
