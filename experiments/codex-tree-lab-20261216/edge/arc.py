"""Uniform ternary curvature along an interval of p. Integer enclosures only."""
from fractions import Fraction as F
from math import factorial
import json

S=1<<60


def need(ok,why):
    if not ok:
        raise ArithmeticError(why)


class B:
    """Real ball (m +/- w)/S."""
    __slots__="m","w"

    def __init__(self,m,w=0):
        need(type(m) is int and type(w) is int and w>=0,"ball data")
        self.m,self.w=m,w

    def __add__(self,y):
        if type(y)==int:
            return B(self.m+y*S,self.w)
        return B(self.m+y.m,self.w+y.w)

    __radd__=__add__

    def __neg__(self):
        return B(-self.m,self.w)

    def __sub__(self,y):
        return self+-y

    def __mul__(self,y):
        if type(y)==int:
            return B(self.m*y,self.w*abs(y))
        err=abs(self.m)*y.w+(abs(y.m)+y.w)*self.w
        return B((self.m*y.m)//S,err//S+2)

    __rmul__=__mul__

    def times(self,k,n):
        need(n>0,"denominator")
        return B((k*self.m)//n,(abs(k)*self.w)//n+2)

    def inv(self):
        a=abs(self.m)
        need(a>self.w,"singular")
        return B(S*S//self.m,S*S*self.w//(a*(a-self.w))+2)

    def maxabs(self):
        return abs(self.m)+self.w

    @staticmethod
    def span(l,h,n):
        need(n>0 and l<=h,"ordered interval")
        return B(((l+h)*S)//(2*n),((h-l)*S)//(2*n)+2)


zero,one=B(0),B(S)


class C:
    """Complex rectangle."""
    __slots__="x","y"

    def __init__(self,x,y):
        self.x,self.y=x,y

    def __add__(self,q):
        return C(self.x+q.x,self.y+q.y)

    def __neg__(self):
        return C(-self.x,-self.y)

    def __sub__(self,q):
        return self+-q

    def __mul__(self,q):
        if type(q)!=C:
            return C(self.x*q,self.y*q)
        return C(self.x*q.x-self.y*q.y,self.x*q.y+self.y*q.x)

    def abs2(self):
        return self.x.maxabs()**2+self.y.maxabs()**2

    def rot(self):
        return C(-self.y,self.x)


class J:
    """Value and derivative with respect to p."""
    __slots__="f","d"

    def __init__(self,f,d):
        self.f,self.d=f,d

    def __add__(self,q):
        return J(self.f+q.f,self.d+q.d)

    def __neg__(self):
        return J(-self.f,-self.d)

    def __sub__(self,q):
        return self+-q

    def __mul__(self,q):
        if type(q)!=J:
            return J(self.f*q,self.d*q)
        return J(self.f*q.f,self.d*q.f+self.f*q.d)

    def im(self):
        return J(C(zero,self.f),C(zero,self.d))

    def pow3(self):
        v=self.f*self.f
        return J(v*self.f,v*self.d*3)

    def pow4(self):
        v=self.f*self.f
        return J(v*v,v*self.f*self.d*4)


def evaluator(p):
    P=J(p,one)
    i=p.inv()
    iq=(1+p).inv()
    Q=J(p*iq,iq*iq)
    r=i.times(1,3)
    scale=J(r*r,-2*i*r*r)
    real_one=J(one,zero)
    complex_one=J(C(one,zero),C(zero,zero))
    frequency=[one]
    for _ in range(64):
        frequency.append(frequency[-1]*(-r))

    def argument(t,j):
        x=t*frequency[j]
        return J(x,x*i*(-j))

    def reduce(A,B,j,t):
        v=argument(t,j)

        def step(U,m):
            Z=m.im()+U*v
            return (U*3+Z*Z*3+Z.pow3()*v)*scale

        return step(A*(real_one-P)+B*P,P-Q),step(A,-Q)

    # Start with the uniform bounds at depth 64. Use all t at once until
    # depth 12, then the individual interval. Convert back to transforms at 2.
    a,b=B(0,S),B(0,32*S)
    U=J(C(a,a),C(b,b))
    V=U
    for j in range(64,12,-1):
        U,V=reduce(U,V,j,B.span(0,8,1))

    def evaluate(t):
        X,Y=U,V
        for j in range(12,2,-1):
            X,Y=reduce(X,Y,j,t)
        v=argument(t,2)
        X=complex_one+((-Q).im()+X*v)*v
        Y=complex_one+((real_one-Q).im()+Y*v)*v
        for _ in range(2):
            X,Y=(X*(real_one-P)+Y*P).pow3(),X.pow3()
        M=X*(real_one-P)+Y*P
        derivative=(M.pow4()*(real_one-Q)+X.pow4()*Q).d
        phase=C(one,zero)
        x=t.times(73,500)
        for k in range(24,0,-1):
            phase=C(one,zero)+phase.rot()*x.times(1,k)
        phase=phase+C(B(0,2),B(0,2))
        value=derivative*phase
        return value.x,value.y*t,-value.x*t*t,max(X.f.abs2(),Y.f.abs2())

    return evaluate


def interval(l,h):
    calc=evaluator(B.span(l,h,10**5))
    vals=[zero,zero,zero]
    n=64
    for k in range(n*8):
        x=calc(B.span(k,k+1,n))
        vals=[a+b for a,b in zip(vals,x[:3])]
        if k*4>=n*15:
            need(x[-1]*100**2<13**2*S*S,"annulus modulus")
    A,B1,D=[x.times(1,n) for x in vals]
    need(A.maxabs()<4*S and B1.maxabs()<4*S,"first derivative bounds")
    need(2*(D.m-D.w)>S,"second derivative slope")
    return [[(v.m-v.w)*1000//S,-((v.m+v.w)*(-1000)//S)] for v in (A,B1,D)]


def verify():
    need(F(6,5)**25/F(factorial(25))<F(2,S),"phase")
    upper=F(202,100)
    w=F(13,100)**12
    need(F(15,4)*upper<8 and upper**3*w<F(1,2),"tail ratio")
    need(2*(8*upper)**3*w/3<F(1,10**6),"tail cost")
    g=F(109,10000)
    floor=F(53,100)
    for delta in [F(0),F(132,10**5)]:
        need(F(541,1000)-4*delta>floor,"density")
        need(floor*(F(35,10**5)+delta/2)>(g+4*delta)**2,"curvature")
    return [interval(l,l+33) for l in range(66869,67001,33)]


if __name__=="__main__":
    print(json.dumps({"integral_derivative_times_1000":verify()}))
