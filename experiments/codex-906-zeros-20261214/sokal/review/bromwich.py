"""Direct Bromwich certificate for the transition law.

Independent of the gap-word inversion. All disks have integer centers
and radii in units of 10**(-28). Only the seed in root() is floating,
and its final enclosure is certified by an exact polynomial check.
"""
from math import factorial, isqrt
from fractions import Fraction as F

S = 10**28
J = 2048
RADIUS = S//10**20
CENTERS = (2338107410460, 4087949444131, 5520559828096,
           6786708090072, 7944133587121, 9022650853341)
P = F("3.14159265358979")
Q = F("3.14159265358980")


def need(ok):
    if not ok:
        raise ArithmeticError("Bromwich certificate failure")


def ceil(a,b):
    return -(-a//b)


# A disk (x,y,r) contains complex z with |Sz-x-iy| <= r.
def real(l,h=None):
    if h is None:
        h=l
    a = l.numerator*S//l.denominator
    b = ceil(h.numerator*S,h.denominator)
    return (a+b)//2,0,ceil(b-a,2)


def norm(z):
    x,y,r=z
    return isqrt(x*x+y*y)+1+r


def add(z,w):
    return z[0]+w[0],z[1]+w[1],z[2]+w[2]


def mul(z,w):
    x,y,r=z
    a,b,c=w
    ball=ceil(r*norm(w)+c*norm(z),S)+2
    return (x*a-y*b)//S,(x*b+y*a)//S,ball


def scale(z,n,d=1):
    return z[0]*n//d,z[1]*n//d,ceil(z[2]*abs(n),d)+2


def root(w):
    # Cube root of exact complex w in the upper half-plane.
    a,b,r=w
    need(r==0 and b>=0)
    z = complex(a/S,b/S)**(1/3)
    x,y=int(z.real*S),int(z.imag*S)
    for _ in range(2):
        u,v=x*x-y*y,2*x*y
        d=u*u+v*v
        x,y=(2*x+(a*u+b*v)*S*S//d)//3,(2*y+(b*u-a*v)*S*S//d)//3
    u,v=x*x-y*y,2*x*y
    error=abs(u*x-v*y-a*S*S)+abs(u*y+v*x-b*S*S)
    need(x>2*S and error < RADIUS*S*S)
    if b:
        need(y>2*RADIUS)
    else:
        need(y==0)
    return x,y,RADIUS


def expz(z):
    need(norm(z)<128*S)
    u=scale(z,1,256)
    p=one=real(1)
    for i in range(31,0,-1):
        p=add(one,scale(mul(u,p),1,i))
    p=add(p,(0,0,1))
    for _ in range(8):
        p=mul(p,p)
    return p


def gaps():
    def d(j):
        if j<=6:
            c=CENTERS[j-1]
            a=F(c-100,10**12)
            b=F(c+100,10**12)
            lo,hi=a**3/2,b**3/2
        else:
            q=F(4*j-1,4)
            a,b=q*P,q*Q
            l=a+F(5,72)/b-F(1,10)/a**3
            h=b+F(5,72)/a+F(1,10)/a**3
            lo,hi=9*l*l/8,9*h*h/8
        # We need floor cbrt(lo)*S, ceil cbrt(hi)*S.
        def below(t):
            n=t.numerator*S**3//t.denominator
            x=1<<((n.bit_length()+2)//3)
            while x**3>n:
                x=(2*x+n//(x*x))//3
            need(x**3<=n<(x+1)**3)
            return x
        return below(lo),below(hi)+1
    a,b=d(1)
    need(b<187*S//100)
    out=[]
    for j in range(2,73):
        l,h=d(j)
        out.append(real(F(l-b,S),F(h-a,S)))
    need(out[0][0]-out[0][2]>138*S//100)
    return out


def budgets(gs):
    # Analytic error comparisons, e in (2.718, 2.72).
    e=F(2718,1000)
    part=sum(F(1,factorial(k)) for k in range(11))
    need(e<part<part+F(2,factorial(11))<F(272,100))
    need(F(272,100)**3<25 and F(272,100)**4<5**3)
    need(F(9,8)*(3*F(43,44))**2>8 and 72**2>17**3)
    # Remaining Airy sum beyond j = 72 for lines at 1 and 4.
    need(F(3,2)*(F(17,2)+F(1,4))/e**32 < F(1,10**11))
    need(F(3,2)*(F(17,5)+F(1,25))/e**80 < F(1,S))
    def pos(x):
        return sum(x**k/factorial(k) for k in range(21))
    need(sum(1/pos(F(x-r,S)) for x,y,r in gs)+F(1,10**11) < F(1,2))
    # Exponential and logarithm truncations.
    need(2*e**64 > S)
    need(2*S<2**32*factorial(32) and 2*S<16**26)
    # Periodic images and the two outer tails of the grid.
    M=F(5,3)*(4+6*factorial(4)*F(3,2)**5)
    need(M<2000 and 2000*5/(e**37-1)<F(1,10**12))
    need(1024**2>100**3)
    tail=30*factorial(4)*F(3,2)**5*sum(F(200,3)**j/factorial(j) for j in range(5))
    need(tail/e**60<F(1,10**16))


def logarithm(i,gs):
    # log R(4 + i*sqrt(-1)/2), principal value.
    z=root(((64-i*i)*S//4,4*i*S,0))
    need(z[0]-z[2] >= 5*S//2)
    u=(0,0,1)   # j>=73
    for g in gs:
        w=mul(z,g)
        if w[0]-w[2]>64*S:
            u=add(u,(0,0,2))
        else:
            u=add(u,expz(scale(w,-1)))
    need(16*norm(u)<S)
    p=real(0)
    for k in range(25,0,-1):
        p=mul(u,add(real(F((-1)**(k-1),k)),p))
    return add(p,(0,0,1))


def packet(gs):
    # Weights for the real projections of the finite trapezoid rule.
    data=[]
    M=[0]*6
    for j in range(J+1):
        c=4 if j==0 else 2
        z=mul(real(1/(c*Q),1/(c*P)),logarithm(j,gs))
        s=(4*S,j*S//2,0)
        col=[]
        for k in range(6):
            col.append(z)
            M[k]+=norm(z)
            z=mul(z,s)
        data.append(col[:5])
    return data,M


def exp_real(x):
    return norm(expz(real(x)))


def proj(data,t):
    base=expz(real(4*t))
    u=real(t/2)
    stride=expz((0,u[0],u[2]))
    centers=[0]*5
    radii=[0]*5
    for col in data:
        for k,w in enumerate(col):
            z=mul(base,w)
            centers[k]+=z[0]
            radii[k]+=z[2]
        base=mul(base,stride)
    return centers,radii


def enclose(state,a,b,k):
    # f_k(t) = I(s^k log R)(t), k in {0,1,2}.
    data,M=state
    t,delta=(a+b)/2,(b-a)/2
    x,r=proj(data,t)
    e=F(r[k]+S//10**10)
    for j in range(k+1,5):
        e+=(abs(x[j])+r[j])*delta**(j-k)/factorial(j-k)
    e+=M[5]*F(exp_real(4*b),S)*delta**(5-k)/factorial(5-k)
    return (x[k]-e)/S,(x[k]+e)/S


def prove(state,l,r,k,sgn,depth=0):
    a,b=enclose(state,l,r,k)
    if (a>0 and sgn>0) or (b<0 and sgn<0):
        return 1
    need(depth<28)
    m=(l+r)/2
    return (prove(state,l,m,k,sgn,depth+1)
            +prove(state,m,r,k,sgn,depth+1))


def main():
    gs=gaps()
    budgets(gs)
    state=packet(gs)
    l,r=F("0.67501629"),F("0.67501630")
    n=prove(state,F(1,2),l,1,1)
    n+=prove(state,l,r,2,-1)
    n+=prove(state,r,F(3,2),1,-1)
    print(n,"cells, t* in",float(l),float(r))
    a,b=enclose(state,l,r,0)
    print("H(t*) between",float(a),float(b))
    need(F("0.59448876")<a<b<F("0.59448877"))
    E=expz(real(1))
    c,d=a*(E[0]-E[2])/S,b*(E[0]+E[2])/S
    print("e H(t*) between",float(c),float(d))
    need(F("1.61598800")<c<d<F("1.61598802"))
    # Dropping the positive frequencies entirely gives the wrong sign.
    val=F(4,5)
    need(enclose(state,val,val,1)[1]<0)
    need(enclose((state[0][:1],state[1]),val,val,1)[0]>0)
    print("Rejected using only frequency zero at t = 0.8")
    print("PASS")


if __name__=='__main__':
    main()
