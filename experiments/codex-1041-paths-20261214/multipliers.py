"""Dyadic interval checks for the outer polynomials in the degree multipliers."""
from fractions import Fraction as F
from math import prod, factorial


S=1<<100

def check(ok):
    if not ok: raise ArithmeticError('failed')

def ceildiv(a,b):
    return -((-a)//b)

class I:
    def __init__(self,a,b):
        self.a,self.b=a,b
        check(isinstance(a,int) and isinstance(b,int) and a<=b)
    def __neg__(self):
        return I(-self.b,-self.a)
    def __add__(self,y):
        if isinstance(y,C):return NotImplemented
        y=box(y)
        return I(self.a+y.a,self.b+y.b)
    __radd__=__add__
    def __sub__(self,y):
        return self+(-y)
    def __rsub__(self,y):
        return -self+y
    def __mul__(self,y):
        if isinstance(y,C):return NotImplemented
        y=box(y)
        a,b,c,d=self.a*y.a,self.a*y.b,self.b*y.a,self.b*y.b
        return I(min(a,b,c,d)//S,ceildiv(max(a,b,c,d),S))
    __rmul__=__mul__
    def __truediv__(self,y):
        y=box(y)
        check(y.a*y.b>0)
        return self*I(S*S//y.b,ceildiv(S*S,y.a))
    def __rtruediv__(self,y):
        return box(y)/self
    def __repr__(self):
        return f'[{self.a/S:.9f},{self.b/S:.9f}]'

def box(x):
    if isinstance(x,I): return x
    check(isinstance(x,(int,F)))
    return I(x.numerator*S//x.denominator,ceildiv(x.numerator*S,x.denominator))

class C:
    def __init__(self,x,y=0):
        self.x,self.y=box(x),box(y)
    def __add__(self,y):
        y=complexbox(y)
        return C(self.x+y.x,self.y+y.y)
    __radd__=__add__
    def __neg__(self):
        return C(-self.x,-self.y)
    def __sub__(self,y):
        return self+(-y)
    def __rsub__(self,y):
        return -self+y
    def __mul__(self,y):
        y=complexbox(y)
        return C(self.x*y.x-self.y*y.y,self.x*y.y+self.y*y.x)
    __rmul__=__mul__
    def conj(self):
        return C(self.x,-self.y)
    def __truediv__(self,y):
        y=complexbox(y)
        return self*y.conj()* (1/(y.x*y.x+y.y*y.y))

def complexbox(x):
    return x if isinstance(x,C) else C(x)

def upper(x):
    return max(abs(x.a),abs(x.b))

def power(t,k):
    return prod([t]*k,start=C(1))

def logsmall(x):
    z=(x-1)/(x+1)
    check(2*upper(z)<=S)
    c=box(0)
    for j in range(59,-1,-1):
        c=box(1)/(2*j+1)+z*z*c
    # Geometric tail < 2 * (1/2)^121 / (1-1/4) < 1/S
    return 2*z*c+I(-1,1)

def log(x):
    check(x.a>0)
    k=0
    while x.a*2<S:
        x=2*x
        k+=1
    return logsmall(x)-k*logsmall(box(2))

def factor(M):
    # Partial pivoting, same row operations for both real right sides.
    A=[row[:] for row in M]
    n=len(A)
    piv=[]
    d=box(1)
    for j in range(n):
        k=max(range(j,n),key=lambda i:upper(A[i][j]))
        A[j],A[k]=A[k],A[j]
        d=d*A[j][j]
        if k!=j:d=-d
        piv.append(k)
        x=1/A[j][j]
        A[j][j]=x
        for i in range(j+1,n):
            q=A[i][j]*x
            A[i][j]=q
            for t in range(j+1,n):A[i][t]-=q*A[j][t]
    def apply(rhs):
        r=[box(v) for v in rhs]
        check(len(r)==n)
        for i,k in enumerate(piv):r[i],r[k]=r[k],r[i]
        for i in range(n):
            for j in range(i):r[i]-=A[i][j]*r[j]
        for i in range(n-1,-1,-1):
            for j in range(i+1,n):r[i]-=A[i][j]*r[j]
            r[i]*=A[i][i]
        return r
    return d,apply

def exponential(x):
    check(upper(x)<=5*S)
    check(2*5**55*S<factorial(55))
    y=box(1)
    for k in range(54,0,-1):y=1+x*y/k
    return y+I(-1,1)

seeds={
    5: (-260, [
        -156808304584973, -29433755385881, 109848270557662,
        -40207257585891, 89906161150895,
    ]),
    8: (-260, [
        12507579654397, -161267714072925, -44211668653139,
        3569725753051, 106048239268028, -70556206285027,
        61301517483448, 37853058101057, 96228779617179,
    ]),
    9: (-299, [
        -110609408869682, -293088961411924, -376652025945585,
        -31763948774134, 123234296552982, -65630504918191,
        58940169143256, -31568927921132, 45505765693026,
        51464258949899, 102496986441268,
    ]),
    11: (106, [
        -26352192846216, -50720128681337, -12379662062592,
        71064656644443, -34360920933590, 53961468904406,
        -63683129776427, 43467811510041, -37238548228864,
        37173824719752, 9503112989312, 93157786752516,
        81618291030571, 47860677722130,
    ]),
    13: (-232, [
        -57999573902405, -164099778687677, -262977618960482,
        -312328627111592, -296251453238608, -36301737763888,
        118267871685902, -78973763899533, 42111406180149,
        -39094531420324, 31953640517153, -8624069603157,
        92284066156018, 4860809301259, 68390000773945,
        80848488660749, 77873769702785,
    ]),
    17: (158, [
        -25620837350654, 73644782614840, -129569512076406,
        179472517791743, -209486655350482, 212039155311712,
        -190920176446389, -112571080577695, 40475073599692,
        -90016310543111, 59831450231400, -30293429515542,
        68050843974246, -27352430299665, 88618204625673,
        17445292167876, 57143228136091, 39540709690708,
        80758272149124, 44295865954059, 25760862517586,
        82428306034676, 32149706159641,
    ]),
    15: (170, [
        -48942421759156, 109475404579223, -112318814933430, 34945662577641,
        82017968625661, -166709757290066, -69934207973097, 41765476574083,
        -97906625082174, 40186696729224, -49490500786366, 92295209393618,
        10214771791960, 68544698917652, 25799010752531, 86590087064167,
        45667225450317, 30567803636037, 79800483573238, 36223590407241,
    ]),
    19: (244, [
        -94185855757821, -84211307947814, 97781925230250, 188751819938812,
        16008825754289, -197932805367298, -149699322058505, 103729541296624,
        -51960813584135, 59493668117928, -89740344509500, 31308737625670,
        -57532807088241, 29032266456935, -51662292776348, 82129305111687,
        -33044164320949, 69750309752354, 6409397187618, 107607623809443,
        61056055248423, 89188326246928, 68479660393914, 33977231451338,
        92268068598185, 33074281148575,
    ]),
    21: (-123, [
        -11525219769395, -44074383304453, -100850062946758, -152108053826522,
        -163282602731691, -161490881772847, -186176492717704, -204936502697995,
        -174460848821638, -41025080940620, 110931719330223, -83741093791535,
        25944964649950, -55307048830291, 68997623240835, -45048547116227,
        21818228736363, -30734062489854, 36373435434971, -18300267031113,
        76077886452660, 1962403939882, 92036596572842, 50203939145201,
        60423420918056, 50533963324680, 83747285976324, 95477393654455,
        49118165345603,
    ]),
    23: (283, [
        -117643965536283, -159898064556195, -8522694989156, 202744164492809,
        240287699038428, 35482141598309, -212113844781462, -251524720699341,
        -55099024331440, 189308384378046, -55452149875211, 66707694007246,
        -93172572011478, 26335266074842, -66361614699555, 71900729324228,
        -60819841679529, 24908502894799, -42569456859297, 58660473922835,
        -18811785509678, 97850629478060, -7984050556525, 82808699563480,
        34553299996388, 103568266360776, 76157288438621, 78721812043095,
        76239070017159, 30568578029543, 97141890797876, 28361013210394,
    ]),
}

def norm(z):
    return z.x*z.x+z.y*z.y


def shape(q, setup_only=False):
    a=(q-1)//2
    r=q-1-2*(a-1)
    last,values=seeds[q]
    center=[box(F(x,10**14)) for x in values]
    def unpack(X):
        f=X[:a-1]+[box(F(last,100))]
        T=[C(t) for t in X[a-1:a-1+r]]
        T+=[C(*X[j:j+2]) for j in range(a-1+r,len(X),2)]
        return f,T
    def profile(X):
        f,T=unpack(X)
        out=[]
        for t in T:
            p=[C(1)]
            for j in range(q): p.append(p[-1]*t)
            y=p[q]+sum(p[j]*f[j-1] for j in range(1,a+1))
            u=q*p[q-1]+sum(j*p[j-1]*f[j-1] for j in range(1,a+1))
            v=q*(q-1)*p[q-2]+sum(j*(j-1)*p[j-2]*f[j-1] for j in range(2,a+1))
            out.append((y,u,v,p[1:a],[j*p[j-1] for j in range(1,a)]))
        return out
    def newton(width):
        pin=profile(center)
        wide=profile([x+I(-width,width) for x in center])
        mat=[];rhs=[]
        for (y0,u0,*_),(_,u,v,S0,S1) in list(zip(pin,wide))[r:]:
            mat.append([(z-u*w/v).y for z,w in zip(S0,S1)])
            rhs.append((u*u0/v-y0).y)
        _,solve=factor(mat)
        df=solve(rhs)
        dt=[]
        for i,((_,u0,*_),(_,_,v,_,S1)) in enumerate(zip(pin,wide)):
            d=(-u0-sum(w*x for w,x in zip(S1,df)))/v
            dt.append(d.x)
            if i>=r:dt.append(d.y)
        return df+dt
    # Eliminate root displacements before interval LU. The same
    # averaged derivative bounds apply along any segment in the box.
    width=(S+10**11-1)//10**11
    delta=newton(width)
    check(len(delta)==len(center)==q+a-2 and all(upper(t)*10**12<S for t in delta))
    # The first step proves existence. Subsequent steps refine
    # the enclosure by centering on a dyadic midpoint correction.
    for step in range(2):
        center=[x+I((u.a+u.b)//2,(u.a+u.b)//2) for x,u in zip(center,delta)]
        width=max(u.b-u.a for u in delta)+1
        delta=newton(width)
    f,T=unpack([x+y for x,y in zip(center,delta)])
    Z=T[:r]+[z for t in T[r:] for z in (t,t.conj())]
    check(all(t.y.a>0 for t in T[r:]))
    for j,t in enumerate(Z):
        check(norm(t).a>0 and all(norm(t-u).a>0 for u in Z[:j]))
    print('q',q,'enclosure width',max(u.b-u.a for u in delta)/S, flush=True)
    if setup_only:return f,T
    certify(q,f,T)

def certify(q,f,T):
    a=(q-1)//2
    b=q//2
    nreal=q-1-2*(a-1)
    Z=T[:nreal]+[z for t in T[nreal:] for z in (t,t.conj())]
    g=f[0]
    check(g.a*g.b>0)
    def average(t):
        row=[t.x]
        for j in range(2,a+1):
            z=power(t,j)
            row+=[z.x,-z.y]
        if q%2==0:
            z=power(t,b)
            row.append(z.x+z.y)
        return row+[box(-1)]
    factor([average(t) for t in Z])
    L=[-log(norm(t)) for t in T]
    check(sum(upper(x) for x in L+L[nreal:])<12*S)
    mean=sum(L+L[nreal:])/2
    if q==8:
        check(sum(upper(x) for x in L+L[nreal:])<10*S)
        mean=box(-2)
    check(all(16*norm(t).b<25*S for t in T))
    def rows(M):
        return [[u.x for u in r] for r in M]+[[u.y for u in r] for r in M[nreal:]]
    def vector(v):
        return [t.x for t in v]+[t.y for t in v[nreal:]]
    V=[[power(t,j) for j in range(1,a+1)] for t in T]
    W=[[power(t,j).conj() for j in range(1,b+1)] for t in T]
    def mode(p):
        H=[exponential(p*x) for x in L]
        M=[r+[z*h for z in w] for r,w,h in zip(V,W,H)]
        d,solve=factor(rows(M))
        return d,H,solve
    ref=box({5:F(35,100),8:F(-15,1000),9:F(50,100),11:F(-35,10000),
             13:F(50,100),17:F(13,100),15:F(15,100),19:-8,21:F(85,10000),23:-1150}[q])
    worst=0
    grid=150
    for j in range(grid+1):
        # Half-step instead of the zero endpoint avoids dividing by p=0.
        k=F(j) if j else F(1,2)
        x=(grid**2-k*k)/(grid**2+k*k)
        for y in (x,-x):
            p=box((1+y)/4)
            d=mode(p)[0]
            err=upper(d*exponential(-p*mean)/p/ref-1)
            worst=max(worst,err)
            check(5*err<2*S)
    print('PASS determinant test',q,'sample departure',worst/S,flush=True)
    d,H,solve=mode(box(F(1,3)))
    r=solve([-1]*len(T)+[0]*(a-1))
    rhs=[]
    for t,h in zip(T,H):
        l=1+sum(power(t,j)*((3*j+1)*r[j-1]) for j in range(1,a+1))
        v=sum(power(t,j)*((3*j-1)*r[j+a-1]) for j in range(1,b+1))
        w=power(t,q-2)*(q*(q-1))+sum(power(t,j-2)*(j*(j-1)*f[j-1]) for j in range(2,a+1))
        rhs.append(-v*v/(w*power(t,3)*18)+(l*l/(w*t*18)).conj()*h)
    s=solve(vector(rhs))
    coef=-(8*r[a]*r[a]*r[a]+12*r[0]-4*f[1]/g)/(54*g*g)+2*s[a]/(3*g)
    check(coef.a>S or coef.b<-S)
    print('PASS cubic',q,coef,flush=True)

if __name__=='__main__':
    check(2*factorial(22)*12**23*6**81*10**12<factorial(82))
    for degree in sorted(seeds):
        shape(degree)
