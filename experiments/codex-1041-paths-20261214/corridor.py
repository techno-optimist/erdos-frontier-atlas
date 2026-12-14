"""Enclose an intrinsic distance for the degree-16 example. Python 3.9+."""
from fractions import Fraction as F
from math import comb, isqrt, lcm
from pathlib import Path
from runpy import run_path

E16 = run_path(str(Path(__file__).with_name("evenpaths.py")))["E16"]
D = 10**12
s = F(3,500)
rho = 1-F(1,10**49)
base = (-16336190054927, -165864121112033)
end = (-105732214027274, 128835075560456)
# In this program T=(X+iY)/D. All coordinates in the tables are integers.
error = F(1,10**13)


def need(condition, message):
    if not condition:
        raise ArithmeticError(message)


def plus(z,w):
    return z[0]+w[0], z[1]+w[1]


def diff(z,w):
    return z[0]-w[0], z[1]-w[1]


def times(z,w):
    return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]


def dot(z,w):
    return z[0]*w[0]+z[1]*w[1]


def polynomial():
    raw = [(F(0),F(0))]*17
    raw[16] = (F(0), F(1))
    for k,(x,y) in enumerate(E16["a"],1):
        a,b = F(x,10**14), F(y,10**14)
        raw[k] = a,b
        if k < 8:
            raw[16-k] = -b*s**(16-2*k), -a*s**(16-2*k)
        else:
            need(a == -b, "self-pair")
    terms = [(x/D**j,y/D**j) for j,(x,y) in enumerate(raw)]
    M = lcm(*(v.denominator for term in terms for v in term))
    return [(int(x*M),int(y*M)) for x,y in terms], M


Q, M = polynomial()


def real(z):
    w = Q[-1]
    for t in reversed(Q[:-1]):
        w = plus(times(w,z),t)
    return w[0]


def outside(z):
    return D*real(z) < -M


def endpoints():
    need(1+s**16/D > rho**(-16), "outside margin")
    for z in (base,end):
        v = s*z[0]/D, s*z[1]/D
        need((1-error)**2 < dot(v,v) < (1+error)**2, "direction")
        w = v
        for _ in range(4):
            w = times(w,w)
        err = abs(w[1]+1)+abs(w[0])
        tail = sum(comb(16,j)*(1+error)**(16-j)*error**j for j in range(2,17))
        need(err + tail + F(1,10**18) < 16*(1-error)**15*error, "root disk")
        need((1+2*error)**16-1+F(1,10**18) < 1, "join")


def barrier(y,sign):
    # Find an exterior point just past the level Re Q=-1/D.
    a,b = (0,D//10) if sign == -1 else (D//4,0)
    need(outside((b,y)) and not outside((a,y)), "initial bracket")
    while abs(a-b) > 1:
        x = (a+b)//2
        if outside((x,y)):
            b = x
        else:
            a = x
    need(outside((b,y)), "forbidden point")
    return (b,y),sign


def rows(n=510):
    for a,b,k,sig,curv in [(-1195,-1120,n//5,-1,F(28,100)),
                           (-122,-51,n,1,F(9,2))]:
        step = F((b-a)*D,1000*(k-1))
        offset = int(curv*step**2/D)+1
        for i in range(k):
            y = a*(D//1000)+round(i*step)
            z,sig = barrier(y,sig)
            yield z, sig, plus(z,(sig*offset,0))


def string(rays):
    # Only proposes points. No optimum property of this routine is used.
    choices = rays+[(end,1),(end,-1)]
    path = [(base,0)]
    i = 0
    while i < len(choices):
        lo = hi = None
        j = i
        while j < len(choices):
            p,sign = choices[j]
            x,y = diff(p,path[-1][0])
            q = F(x,y)
            if sign == 1:
                if hi is not None and q > hi:
                    i = right
                    break
                if lo is None or lo < q:
                    lo,left = q,j
            else:
                if lo is not None and q < lo:
                    i = left
                    break
                if hi is None or hi > q:
                    hi,right = q,j
            j += 1
        if j == len(choices):
            break
        path.append(choices[i])
        i += 1
    return path+[(end,0)]


def crosses(path,rays):
    j = 1
    for (x,y),sign in rays:
        while path[j][1] < y:
            j += 1
        a,b = path[j-1],path[j]
        need(sign*((a[0]-x)*(b[1]-y)+(b[0]-x)*(y-a[1]))>0, "wrong side")


def segment(a,b,root=False):
    # Coefficients of M Q((a+t(b-a))/D) by integer Horner expansion.
    h = diff(b,a)
    f = [Q[16]]
    for k in reversed(range(16)):
        f = [plus(x,y) for x,y in zip([Q[k]]+[times(z,h) for z in f],
                                      [times(z,a) for z in f]+[(0,0)])]
    # Multiply 2 Re Q - s^16 |Q|^2 by M^2 den(s)^16.
    # If b is a nominal root, allow all complex changes of size 17
    # in its integer grid coordinates. In f_j the factor h^j changes.
    norm = [abs(x)+abs(y) for x,y in f]
    r = [0]*17
    if root:
        length = max(map(abs,h))
        need(error*D/s < 17 and length > 1700, "edge perturbation")
        r = [(34*j*t+length-1)//length for j,t in enumerate(norm)]
    coeff = [0]*33
    for i,z in enumerate(f):
        coeff[i] += 2*M*s.denominator**16*(z[0]-r[i])
        for j,w in enumerate(f):
            coeff[i+j] -= s.numerator**16*(dot(z,w)+r[i]*(r[j]+norm[j])+r[j]*norm[i])
    weights = [comb(32,k) for k in range(33)]
    common = lcm(*weights)
    v = [x*(common//d) for x,d in zip(coeff,weights)]
    beta = [sum(comb(k,i)*v[i] for i in range(k+1)) for k in range(33)]

    def count(r,depth):
        if min(r)>0:
            return 1
        need(depth>0 and r[0]>0 and r[-1]>0, "nonpositive path")
        left,right = [],[]
        while r:
            left.append(r[0] << (len(r)-1))
            right.append(r[-1] << (len(r)-1))
            r = [x+y for x,y in zip(r,r[1:])]
        return count(left,depth-1)+count(right[::-1],depth-1)
    return count(beta,22)


def bounds(low,up):
    # Round each horizontal direction component monotonically toward 0.
    B = 10**20
    dual = []
    score = 0
    for (a,_),(b,_) in zip(low,low[1:]):
        e = diff(b,a)
        x = isqrt(e[0]**2*B**2//dot(e,e))
        w = (x if e[0]>=0 else -x,isqrt(B*B-x*x))
        need(dot(w,w)<=B**2, "dual norm")
        dual.append(w)
        score += dot(w,e)
    for (_,sign),a,b in zip(low[1:-1],dual,dual[1:]):
        need(sign*(a[0]-b[0])>=0, "dual turn")
    lower = F(score,B*D)
    upper = sum(isqrt(dot(e,e)*B**2)+1 for e in map(diff,up[1:],up))
    return rho*(s*lower-2*error), rho*(s*F(upper,B*D)+2*error)


def bracket(n=510):
    endpoints()
    data = list(rows(n))
    low = string([(z,sign) for z,sign,_ in data])
    up = [p for p,_ in string([(v,sign) for _,sign,v in data])]
    need((up[0],up[-1])==(base,end) and (low[0][0],low[-1][0])==(base,end),
         "path ends")
    need(all(a[1]<b[1] for a,b in zip(up,up[1:])), "reference order")
    need(all(a[1]<b[1] for (a,_),(b,_) in zip(low,low[1:])), "barrier order")
    rays = {(v,i) for v,i,_ in data}
    need(all(item in rays for item in low[1:-1]), "rays")
    crosses(up,low[1:-1])
    print("Obstacles",len(low)-2,"segments",len(up)-1,"subsegments",
          segment(up[1],up[0],True)+segment(up[-2],up[-1],True)
          +sum(segment(a,b) for a,b in zip(up[1:-2],up[2:-1])))
    L,U = bounds(low,up)
    print("Outward bounds in units of 10^-13",int(L*10**13),int(U*10**13)+1)
    return L,U,low,up


def reject(what,operation,expected):
    try:
        operation()
    except ArithmeticError as exc:
        need(str(exc)==expected, "unexpected control failure")
        print("Rejected",what)
        return
    raise ArithmeticError("damaged witness accepted")


if __name__=="__main__":
    L,U,low,up = bracket()
    need(F("2.0007657729") < L < U < F("2.0007657735"), "bracket")

    j = len(low)//2
    z,sign = low[j]
    rev = low[:j]+[(z,-sign)]+low[j+1:]
    reject("reversed half-ray",lambda:crosses(up,rev[1:-1]),"wrong side")
    reject("wrong dual inequality",lambda:bounds(rev,up),"dual turn")
    reject("path through a forbidden point",lambda:segment(up[1],z),"nonpositive path")
