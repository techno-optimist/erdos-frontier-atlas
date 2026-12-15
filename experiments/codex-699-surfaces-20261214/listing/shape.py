"""Exact rational checks for the varying column counts. Standard library only."""
from fractions import Fraction as F


def check(t):
    if not t:
        raise ArithmeticError("unexpected comparison")


def f(e):
    return F(1,4)+min(e,F(0))/4-5*max(e,F(0))/16


def costs(e):
    h=f(e)
    pos=max(e,F(0))
    neg=max(-e,F(0))
    # Integrate min(w,w/2+e_+/4,1/8+e/2) by its three linear pieces.
    c=min(h,pos/2)
    d=min(h,F(1,4)+e-pos/2)
    check(0<=c<=d<=h)
    q=c*c/2+(d-c)*(c+d+pos)/4+(h-d)*(F(1,8)+e/2)
    check(q==h*h/2-(h-c)**2/4-(h-d)**2/4)
    return (h+pos/3,h*h/2,pos*h/2+pos**2/12,neg*h/2,pos**2/18,q)


def integral():
    # Every entry has degree at most two on each of these intervals.
    knots=(F(-1,4),F(0),F(4,13),F(3,4))
    total=[F(0)]*6
    for a,b in zip(knots,knots[1:]):
        for t,w in ((a,1),((a+b)/2,4),(b,1)):
            for i,v in enumerate(costs(t)):
                total[i]+=w*v*(b-a)/6
    return total


def margin(x,u,p):
    r=p-u-max(x,1-3*x-2*u)/6
    s=(60151-25129*x-49159*u)/F(1277952)
    return n*n/2+n*r/2-r*r/24-s


def columns(R):
    check(R%8==0)
    J=R//8+2
    def col(E,j,k):
        i=(E+2*j-3*k)//2
        check(E==2*i-2*j+3*k and min(i,j,k)>=0 and (j<2 or k<2))
        q=0 if k>=2 else min(i//2,j,J+i-j+k)
        check(q>=0 and i>=2*q and j>=q and J+i-j+k>=q)
        check(2*(J+i-j+k-q)+k+2*q==2*J+E<R+4)
        return (i,j,k,q)
    for E in range(-R//4,3*R//4):
        for j in (0,1):
            for k in range(2+E%2,(E+2*j)//3+1,2):
                yield col(E,j,k)
        k=E%2
        j=max(0,(3*k-E)//2)
        for z in range(int(R*f(F(E,R)))):
            yield col(E,j+z,k)


n,t,a,b,c,q=integral()
check(n==F(127,512) and q==F(3837,425984))
s=(t+a+c,t-a+2*b-2*c,-a+b-c-q,-a+b-c+q,2*q-c)
check([1277952*v for v in s]==[60151,-25129,-49159,-26137,13038])
print("n and weight integrals",n,t,a,b,c,q)
schedules=[
    (".20000",".0888",".19995",3306),
    (".19999",".0887",".19995",6530),
    (".19999",".0830",".19800",5138),
    (".19999",".0805",".19720",10938),
    (".19900",".0838",".19895",7225),
    (".19830",".0805",".19826",2992),
]
rmax=F(".17")
gp=n/2-rmax/12
check(gp>F(".109") and 2*gp>s[4] and s[3]<0)
check(-2*gp/3<s[2] and s[1]-s[2]/2<0)
for x,u,p,expected in schedules:
    X,U,P=map(F,(x,u,p))
    check(X>=F(1,6))
    check(P-U-max(X+2*U,1-3*X)/6>F(".04"))
    check(P-X/6<rmax<2*n)
    gap=margin(X,U,P)
    check(gap>0 and int(10**9*gap)==expected)
    check(P+F(".00001")<X)
    print("x*,u*,p",x,u,p,"margin in billionths >=",expected)
check(margin(F(".2"),F(".09"),F(".19995"))<0)
for R in [8,16,32,64,128]:
    data=list(columns(R))
    check(len(data)==len({(i,j,k) for i,j,k,_ in data}))
print("PASS, including a rejected schedule and sample column checks")

# The degree-fifteen schedule used to avoid the fixed-divisor tests.
X,U,P=map(F,(".202",".0742",".20198"))
q=max(X,1-3*X-2*U)
gap=margin(X,U,P-q/30)   # 1/6 + 1/30 = 1/5
check(P-U-max(X+2*U,1-3*X)/5>F(".04"))
check(P-X/5<rmax and -3*gp/5<s[2])
check(int(gap*10**9)==19501 and P+F(".00001")<X)
z=max(F(".086"),q-F(".1578"))
check(z==F(".0878") and F(".1578")+z/2+F(".00001")==F(".20171"))
check(X/(1+X)==F(101,601))
check(F(1,6)-F(199,1199)==F(5,7194))
print("Degree fifteen, margin in billionths >=",int(gap*10**9))
