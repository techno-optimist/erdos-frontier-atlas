"""Combined exact certificates for the independent and correlated pair laws."""
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parent
powers = run_path(str(ROOT/"powers.py"))
log_interval = powers["log_interval"]
normalized_psd = powers["normalized_psd"]
tighter = run_path(str(ROOT/"tighter.py"))
lower = tighter["lower"]
neg_cross = tighter["neg_cross"]
neg_entropy = tighter["neg_entropy"]
derivative = tighter["derivative"]
T, D = Q(".357285067"), Q(".262920754")
MU, THETA = Q(".227251"), Q(".8877793")


def binary(c,q,mu=MU):
    """Lower bound on 4 theta log 2 minus the combined affine majorant."""
    t, d = T, D
    u, v = (1-t+d)/2, d/(2-2*t)
    a, r, z = (1-t)/2, (1-t*t)/2, (1-t+2*t*t)/2
    correlated = neg_cross(4*c,4-4*c,t)
    correlated += [(q-2*c,t-d/2),(-2+2*c+q,1-t-d/2),(-2*q,d/2)]
    correlated += neg_cross(q,1-q,d)
    correlated += neg_cross(1-c+q,1+c-q,u)
    correlated += neg_cross(q/2,1-c-q/2,v)
    independent = neg_cross(2*r,2-2*r,r) + neg_entropy(z)
    independent += neg_cross((1-t)*a,(1-t)*(1-a),a)
    slope = derivative(2*t,r) + derivative(Q(1,2)-2*t,z)
    slope += neg_cross(-a,a-1,a) + derivative(a,a)
    return lower([(4*THETA,Q(2))] + [((1-mu)*x,y) for x,y in correlated]
                 + [(mu*x,y) for x,y in independent]
                 + [(mu*(c-t)*x,y) for x,y in slope])


def reciprocal(w):
    """Reciprocal product of the five trial probabilities from a joint law."""
    e = len(w)-1
    active = [(c,u) for c in range(e+1) for u in range(e+1) if w[c][u]>0]
    if sum(map(sum,w)) != 1 or min(map(min,w)) < 0:
        raise ValueError("invalid probability table")
    r = [Q(0)]*(e+1)
    v = [Q(0)]*(e+1)
    cd, uv = {}, {}
    for c,u in active:
        d,j = min(c,u),abs(c-u)
        r[d] += w[c][u]/2
        r[d+e-c] += w[c][u]/2
        v[j] += w[c][u]
        cd[c,d] = cd.get((c,d),0) + w[c][u]
        uv[u,j] = uv.get((u,j),0) + w[c][u]
    out = {}
    for c,u in active:
        d,j = min(c,u),abs(c-u)
        out[c,u] = cd[c,d]*uv[u,j]/(w[c][u]**2*r[d]*r[d+e-c]*v[j])
    return out


def correlated(e):
    if e<=8:
        table = powers["W"](e)
    else:
        table = [[(1 if i==e else 2) if i==j else 0
                  for i in range(e+1)] for j in range(e+1)]
    w = normalized_psd(table)
    pi = list(map(sum,w))
    t = {key:cost*(w[c][u]/(pi[c]*pi[u]))**2
         for key,cost in reciprocal(w).items() for c,u in [key]}
    return max(log_interval(t[c,u]*t[u,c])[1]/8 for c,u in t)


def independent(e,uniform=False):
    if e==2 and not uniform:
        p = [Q(52,100),Q(33,100),Q(15,100)]
    else:
        p = [Q(1,e+1)]*(e+1)
    w = [[x*(p[e-u]+int(u==0))/2 for u in range(e+1)] for x in p]
    t = reciprocal(w)
    return max(log_interval(t[x,0]*t[x,e-y]*t[y,0]*t[y,e-x])[1]/16
               for x in range(e+1) for y in range(x+1))


def main():
    if not 0<MU<1 or not 0<D<2*T*(1-T):
        raise ArithmeticError("parameters")
    if min(tighter["margins"](Q("1.850326"),T,D)[-2:]) <= 0:
        raise ArithmeticError("quadratic supporting-line bound")
    scale = 10**9
    corners = [(Q(c),Q(q)) for c in (0,1) for q in (0,1)]
    checks = [binary(c,q) for c,q in corners]
    if min(checks) <= Q(1,scale):
        raise ArithmeticError("binary margin")
    print("Binary margins in billionths:", [int(x*scale) for x in checks])
    for e in range(2,17):
        a,b = {2:(880,910),3:(870,920)}.get(e,(886,890))
        z = log_interval(e+1)[0]
        margins = [Q(a,1000)*z-correlated(e),Q(b,1000)*z-independent(e)]
        if min(margins)<=0 or ((1-MU)*a+MU*b)/1000 >= THETA:
            raise ArithmeticError(f"nonbinary digit {e}")
        print("Digit",e,"margins in billionths:",[int(x*scale) for x in margins])
    tail = lower([(THETA-Q(3,4),Q(18)), (-(Q(1,2)-MU/8),Q(2))]
                 + neg_cross(MU/8,3*MU/8,Q(1,4)))
    if tail<=0 or lower([(1,Q("1.850326")),(-Q(".8877794"),Q(2))])<=0:
        raise ArithmeticError("tail or base")
    if min(binary(c,q,Q(".227")) for c,q in corners) >= 0:
        raise ArithmeticError("incorrectly accepted perturbed mixture")
    if independent(2,True) <= Q(91,100)*log_interval(3)[1]:
        raise ArithmeticError("incorrectly accepted uniform trial at two")
    print("Tail margin in billionths:",int(tail*scale))
    print("Rejected perturbed mixture and uniform trial at two")


if __name__ == "__main__":
    main()
