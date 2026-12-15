"""Three fixed odd multipliers, verified at selected input degrees."""
from pathlib import Path
from runpy import run_path

base=run_path(str(Path(__file__).with_name("multipliers.py")))
F,S,I,C,box,power,check,upper,norm,log,exponential,plain=(
    base[t] for t in ("F","S","I","C","box","power","check","upper","norm",
                      "log","exponential","factor"))

# The last coefficient is given in hundredths, the remaining data in 10^-24.
seeds={
    27: (200, [
        -579109441214815216170272, -1220223521971796621979875, -916647722367933372733280,
        746345578411053927244498, 2026652000327885374499169, 1373353924606139989737496,
        53764333307747975770963, -908752630889307543498084, -1867709638475194780457657,
        -1672048269115365863644624, 346461227321371400538877, 2019445017124538686917955,
        -549138996374524766256961, 703487869880171722371515, -909911189909287032058457,
        217170323323891746088709, -718809023385673777644312, 603663922579890654702059,
        -597682752577772095987141, 212025104606906281394713, -460149363407884612910957,
        407974830827974961635690, -439839183799710783991313, 730251258027993358982741,
        -315643806788718107455741, 924367126022643159933604, 73861687891870793384535,
        1014682172870469638446185, 171062675561355409580474, 823345899869394126513766,
        519162423381249437222071, 935625642530288477807051, 796071726875549280287078,
        267863612296400149859226, 831927731964839734105485, 676943971906877504596556,
        972774637441358277411002, 240213285732018974348304,
    ]),
    33: (-200, [
        -241153899216969174393398, -773313894698187895500925, -1558036888013931625775365,
        -2351404248382695711262116, -3156445092307688871121931, -4094615222156973442426652,
        -4603049940631111240668030, -4216350242510569424494714, -3834014298508371230164001,
        -4179816236164899579109866, -4449475437951864606132407, -4075196523932066385214856,
        -3602794446303854229100841, -3263406036425998788111493, -2676414283870757342946379,
        -547742407267428326543361, 1130354902760967406370637, -933362940230070866867652,
        179976157522569442741303, -799867630723793305976381, 514826299917091872959681,
        -587315708598652859829320, 162797063135864435655860, -557147443656286722473538,
        778138081811725971060272, -486407719871597207155309, 412724234181185468191645,
        -417098657453194430450510, 450147019805666188770003, -279759792428110471548661,
        831559263879684119811228, -172781624579908918251220, 943636448214685835795245,
        146094135111471390304005, 990746209398542301879684, 219861228306767957204524,
        629708868894772815328331, 396277507697388409986870, 820454987738206888127364,
        536052464307328601852555, 827481066298199582832355, 765631000112927935231903,
        489716043125949202217439, 821971151165056578119401, 630251240971398768863911,
        1056547783093904369939695, 329649881846192819704676,
    ]),
    39: (200, [
        -500264117196198283849634, -794590459094439537905378, -150027697906589067581849,
        1174478671277108208432461, 1575440438530230988948016, 425519483977527711459840,
        -1069633878821196575998671, -2137166255997385558867108, -2154704849478200750486351,
        -84178069946580379655162, 2549050110892153700448845, 2863968792260343134008151,
        1193843950181255976797273, -631790648542884174775306, -2088234176401108309755859,
        -2259315532979260680322299, -526377492865672763411901, 1409914775946996561413593,
        -635575735286716545693293, 714902833070114213931991, -950693396513974980721323,
        154857281470341469100165, -853248719785594529917323, 448987140112049049477056,
        -680287760300683865237691, 160518740463847985448975, -670715656516550623790394,
        696762986012812128812355, -609619193785340313589092, 392472803880394943649572,
        -492571842758875283133493, 492244904069067891055458, -452753675250080637671940,
        779120903688619385046046, -374083326617616939734896, 905992219360432865817550,
        -115417787759116199693802, 1004550384974312929605947, 18155699792632548347593,
        827471904914175853970697, 208375256110357579748417, 979565006427496453886811,
        230611434955432323735837, 876833317937579770446225, 520717858824215531882789,
        927745629109777210026782, 742515530302214709207835, 150225308386254309874342,
        746625606466451560707762, 768987631342425252431126, 851746197297176941625282,
        332331569142912419151095, 883094658167633112146737, 530059030515036592611492,
        957885568480020231968354, 158150331529184131847172,
    ]),
}


def factor(A):
    # Approximate inverse at the midpoint. These arbitrary integers are
    # used solely for row combinations, which are subsequently exact.
    n=len(A)
    def mid(t):
        return (t.a+t.b)//2
    U=[[mid(x) for x in r]+[S*int(i==j) for j in range(n)] for i,r in enumerate(A)]
    for j in range(n):
        k=max(range(j,n),key=lambda k:abs(U[k][j]))
        U[j],U[k]=U[k],U[j]
        U[j]=[x*S//U[j][j] for x in U[j]]
        for k in range(n):
            if k!=j:
                U[k]=[x-y*U[k][j]//S for x,y in zip(U[k],U[j])]
    def apply(v):
        r=[box(t) for t in v]
        out=[]
        for row in U:
            lo=hi=0
            for x,y in zip(row[n:],r):
                a,b=x*y.a,x*y.b
                lo+=min(a,b)
                hi+=max(a,b)
            out.append(I(lo//S,-((-hi)//S)))
        return out
    B=[apply(col) for col in zip(*A)]
    d,solve=plain([list(r) for r in zip(*B)])
    return d, lambda v:solve(apply(v))

def shape(q):
    a=(q-1)//2
    r=q-1-2*(a-1)
    last,values=seeds[q]
    center=[box(F(x,10**24)) for x in values]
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
    width=(S+10**17-1)//10**17
    delta=newton(width)
    check(len(delta)==len(center)==q+a-2 and all(upper(t)*10**18<S for t in delta))
    f,T=unpack([x+y for x,y in zip(center,delta)])
    Z=T[:r]+[z for t in T[r:] for z in (t,t.conj())]
    check(all(t.y.a>0 for t in T[r:]))
    for j,t in enumerate(Z):
        check(norm(t).a>0 and all(norm(t-u).a>0 for u in Z[:j]))
    print('q',q,'enclosure width',max(u.b-u.a for u in delta)/S, flush=True)
    return f,T


def static(q,T):
    a=q//2
    Z=T[:2]+[z for t in T[2:] for z in (t,t.conj())]
    def average(t):
        row=[t.x]
        for j in range(2,a+1):
            z=power(t,j)
            row+=[z.x,-z.y]
        return row+[box(-1)]
    factor([average(t) for t in Z])
    def sqrt(x):
        check(x.a>0)
        from math import isqrt
        return I(isqrt(S*x.a),isqrt(S*x.b)+1)
    def root(t):
        if t.y.a == 0 == t.y.b:
            return C(sqrt(t.x)) if t.x.a>0 else C(0,sqrt(-t.x))
        u = sqrt((sqrt(norm(t))+t.x)/2)
        return C(u,t.y/(2*u))
    V = [[root(t)*power(t,j) for j in range(q//2)] for t in Z]
    factor([[z.x for z in r]+[-z.y for z in r] for r in V])
    print("PASS mean and alternating mode")


def verify(n,m):
    f,T=shape(n)
    static(n,T)
    a=b=n//2
    nr=2
    g=f[0]
    check(g.a*g.b>0)
    L=[log(norm(t)) for t in T]
    U=[];V=[];alpha=[];beta=[]
    for t in T:
        check(900*norm(t).a>S and 16*norm(t).b<25*S)
        F2=power(t,n-2)*(n*(n-1))+sum(power(t,j-2)*(j*(j-1)*f[j-1]) for j in range(2,a+1))
        alpha.append(C(-1)/(2*F2*power(t,3)))
        beta.append(C(1)/(2*F2*t))
        U.append([power(t,j) for j in range(1,a+1)])
        V.append([power(t,j) for j in range(1,b+1)])
    def mode(p):
        H=[exponential(-p*t) for t in L]
        parts=[u+[v.conj()*h for v in vs] for u,vs,h in zip(U,V,H)]
        M=[[z.x for z in row] for row in parts]+[[z.y for z in row] for row in parts[nr:]]
        d,solve2=factor(M)
        R=solve2([-1]*len(T)+[0]*(a-1))
        LP=[(p+j+1)*R[j] for j in range(a)]
        NP=[(j+1-p)*R[j+a] for j in range(b)]
        ell=[C(p)+sum(z*w for z,w in zip(row,LP)) for row in U]
        nn=[sum(z*w for z,w in zip(row,NP)) for row in V]
        return p,d,ell,nn,H,solve2,R[0],R[a]
    def term(A,B,C):
        p,_,_,_,H,solve2,r1,_=A
        W=[alpha[i]*B[3][i]*C[3][i]+H[i]*(beta[i]*B[2][i]*C[2][i]).conj() for i in range(len(T))]
        t=solve2([w.x for w in W]+[w.y for w in W[nr:]])[a]
        return (1+p)*r1*B[0]*C[0]-2*g*p*(1-p)*t
    def cubic(p):
        r=1-2*p
        A=mode(p)
        B=mode(r)
        q=((1-p)*(1-p)*(1-r)*A[7]*A[7]*B[7]-4*f[1]/g*p*p*r+
           2*term(A,A,B)+term(B,A,A))
        return -q/(6*g*g)
    for k in range(1,m//2):
        d=mode(box(F(k,m)))[1]
        check(d.a*d.b>0)
    print("PASS",m//2-1,"paired modes")
    for M in (m//4,m//2,m):
        k=(M+1)//3
        check(0<2*k<M and 0<2*(M-2*k)<M)
        val=cubic(box(F(k,M)))
        print("input",M,"near-thirds coefficient",val)
        check(val.a*val.b>0)


if __name__=="__main__":
    for q,m in ((27,36),(33,44),(39,52)):
        verify(q,m)
