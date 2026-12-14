"""Second checks of the nominal path and distance. Reuse the proposed vertices."""
from fractions import Fraction as Q
from pathlib import Path
from math import comb, isqrt
import runpy

get = lambda name: runpy.run_path(str(Path(__file__).with_name(name+'.py')))
table = get('evenpaths')['E16']
builder = get('corridor')
D = 10**12
s = Q(3,500)
rho = 1-Q('1e-49')


def need(b):
    if not b:
        raise ArithmeticError('independent path test failed')


def mul(a,b):
    x,y = a
    u,v = b
    return (x*u-y*v,x*v+y*u)


def powers(z):
    out = [(1,0)]
    for _ in range(16):
        out.append(mul(out[-1],z))
    return out


def norm(z):
    return max(abs(z[0]),abs(z[1]))


def prepare():
    # Scale all coefficients of Q(Z/D) by this single integer.
    m = 10**14 * 500**16 * D**16
    terms = {16:(0,m//D**16)}
    for j,(x,y) in enumerate(table['a'],1):
        scale = m//(10**14 * D**j)
        terms[j]=(scale*x,scale*y)
        if j<8:
            scale = m*3**(16-2*j)//(10**14 * D**(16-j)*500**(16-2*j))
            terms[16-j]=(-scale*y,-scale*x)
    return m,terms


M,terms = prepare()


def exterior(z):
    v = powers(z)
    r = sum(mul(a,v[j])[0] for j,a in terms.items())
    need(r<0 and rho**16*(1-s**16*Q(r,M))>1)


def positive(a,b,depth=0):
    # On the interval mapped from [-1,1], bound Re Q below from Taylor
    # coefficients. Bound |Q| above independently, without squaring a series.
    need(depth<36)
    v = powers((a[0]+b[0],a[1]+b[1]))
    w = powers((b[0]-a[0],b[1]-a[1]))
    m = M << (16*(depth+1))
    R = I = x0 = y0 = 0
    for i in range(17):
        x=y=0
        for j,c in terms.items():
            if j<i:
                continue
            u,t = mul(v[j-i],c)
            k = comb(j,i) << ((depth+1)*(16-j))
            x += k*u
            y += k*t
        x,y = mul((x,y),w[i])
        if not i:
            x0,y0 = x,y
        else:
            R += abs(x)
            I += abs(y)
    if 2*500**16*m*(x0-R) > 3**16*((abs(x0)+R)**2+(abs(y0)+I)**2):
        return 1
    c = v[1]
    return positive((2*a[0],2*a[1]),c,depth+1)+positive(c,(2*b[0],2*b[1]),depth+1)


def segment_data(a,b):
    dx,dy = b[0]-a[0],b[1]-a[1]
    need(dy>0)
    return Q(dx,dy), isqrt((dx*dx+dy*dy)*10**24)


def independent():
    rows = list(builder['rows']())
    proposed = builder['string']
    first = proposed([(a,r) for a,r,_ in rows])
    path = [x for x,_ in proposed([(x,r) for _,r,x in rows])]
    need(len(first)==len(path)==584)
    need(path[0]==first[0][0]==(-16336190054927,-165864121112033))
    need(path[-1]==first[-1][0]==(-105732214027274,128835075560456))
    for z in path[0],path[-1]:
        q = powers((s*z[0]/D,s*z[1]/D))[16]
        need(abs(q[0])+abs(q[1]+1)<Q('1e-12'))
    # Here we bound distances to the nominal endpoints. Allow 10^-13
    # at each end via the short joins in Section 3 of the proof.
    lower = [segment_data(a,b) for (a,_),(b,_) in zip(first,first[1:])]
    upper = [segment_data(a,b) for a,b in zip(path,path[1:])]
    for j,((x,y),sign) in enumerate(first[1:-1],1):
        exterior((x,y))
        # x/sqrt(1+x^2) is increasing, so the exact unit directions work.
        need(abs(sign)==1 and sign*(lower[j-1][0]-lower[j][0])>=0)
        i = next(i for i,p in enumerate(path) if p[1]>=y)
        need(i>0)
        px,py = path[i-1]
        need(sign*(px+(y-py)*upper[i-1][0]-x)>0)
    pieces = sum(positive(a,b) for a,b in zip(path,path[1:]))
    L = rho*(s*sum(x for _,x in lower)/10**24-Q('2e-13'))
    U = rho*(s*sum(x+1 for _,x in upper)/10**24+Q('2e-13'))
    need(Q("2.0007657729450")<=L<U<=Q("2.0007657734343"))
    print('Confirmed the same enclosure by integer Taylor tests on',pieces,'pieces')


if __name__ == '__main__':
    independent()
