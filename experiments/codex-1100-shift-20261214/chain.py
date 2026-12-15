"""Exact entropy checks using the chain rule for the independent experiment."""
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path

lib = run_path(str(Path(__file__).with_name("combined.py")))
lower, neg_cross, neg_entropy, derivative, log_interval, correlated = (
    lib[key] for key in ("lower", "neg_cross", "neg_entropy", "derivative",
                         "log_interval", "correlated"))
T, D, MU = map(Q, (".351590204", ".256343106", ".297852125"))
THETA, BETA, BASE = map(Q, (".8871193", ".8871194", "1.84948"))
HALF = Q(1, 2)


def check(ok):
    if not ok:
        raise ArithmeticError("failed chain bound")


def scale(a, terms):
    return [(a*c, z) for c,z in terms]


def args(t):
    return (1-t*t)/2, (1-t+2*t*t)/2, (1-t)/2


def tangent(x,t,left):
    # Minus the tangent at t evaluated at x.
    r,z,a = args(t)
    value = scale(2, neg_entropy(r)) + neg_entropy(z)
    slope = derivative(2*t,r) + derivative(HALF-2*t,z)
    if left:
        value += scale(HALF-t, neg_entropy(a))
        slope += scale(-1, neg_entropy(a)) + derivative((HALF-t)/2,a)
    return value + scale(x-t, slope)


def binary(c,q,mu=MU):
    t,d = T,D
    u,v = (1-t+d)/2, d/(2-2*t)
    neg = neg_cross(4*c,4-4*c,t)
    neg += [(q-2*c,t-d/2),(-2+2*c+q,1-t-d/2),(-2*q,d/2)]
    neg += neg_cross(q,1-q,d)
    neg += neg_cross(1-c+q,1+c-q,u)
    neg += neg_cross(q/2,1-c-q/2,v)
    return [((4-mu/2)*THETA,Q(2))] + scale(1-mu,neg) + scale(mu,tangent(c,t,True))


# Inclusive upper endpoint of a range of cutoffs, followed by positive
# trial weights in increasing digit order. Normalize each row separately.
TRIALS = {
    2: [(0,[491,305,204]), (2,[382,406,212])],
    3: [(3,[273,251,300,176])],
    4: [(2,[187,218,227,195,173]), (4,[138,185,251,266,159])],
    5: [(3,[125,194,179,189,146,168]), (5,[79,198,161,206,203,153])],
    6: [(3,[124,143,168,155,161,148,101]), (6,[58,167,153,156,182,158,126])],
    7: [(7,[68,149,138,135,134,135,118,124])],
}


def trial(e,k,weights):
    check(len(weights)==e+1 and min(weights)>0)
    p = [Q(x,sum(weights)) for x in weights]
    q = [(p[e-u]+int(u==0))/2 for u in range(e+1)]
    r,v,uj = [Q(0)]*(e+1),[Q(0)]*(e+1),{}
    for x,px in enumerate(p):
        for u,qu in enumerate(q):
            a,j = min(x,u),abs(x-u)
            w = px*qu
            r[a] += w/2
            r[a+e-x] += w/2
            v[j] += w
            uj[u,j] = uj.get((u,j),0) + w
    suffix = [sum(q[h:]) for h in range(e+1)]
    def L(h,u):
        return suffix[h]/q[u] if u>=h else Q(1)
    def cost(x,u):
        a,j = min(x,u),abs(x-u)
        common = uj[u,j]/(p[x]*q[u]*r[a]*r[a+e-x]*v[j])
        return (common*L(max(x,k),u))**2/L(k,u)
    values = [[cost(x,u) for u in range(e+1)] for x in range(e+1)]
    return max(values[x][0]*values[x][e-y]*values[y][0]*values[y][e-x]
               for x in range(e+1) for y in range(x+1))


def independent(e):
    rows = TRIALS.get(e, [(e,[1]*(e+1))])
    def weights(k):
        return next(w for last,w in rows if k<=last)
    return log_interval(max(trial(e,k,weights(k)) for k in range(e+1)))[1]/32


def main():
    check(0<T<HALF and 0<D<2*T*(1-T) and 0<MU<1 and THETA<BETA)
    r,z,a = args(T)
    rem = Q(3,4)+T/2-Q(25,48)+lower(
        derivative(1,r)+derivative(-1,z)+derivative(-HALF,a))
    y = Q(".561")
    endpoints = [lower(tangent(x,y,False)+scale(-1,tangent(x,T,True)))
                 for x in (HALF,Q(1))]
    check(rem>Q(".076") and min(endpoints)>Q(".0046"))
    corners = [lower(binary(Q(c),Q(q))) for c in (0,1) for q in (0,1)]
    check(min(corners)>Q(1,10**9))
    print("Tangent checks and binary margins, billionths",
          [int(x*10**9) for x in [rem]+endpoints+corners])
    for e in range(2,22):
        margin = ((1-MU/8)*THETA*log_interval(e+1)[0]
                  -(1-MU)*correlated(e)-MU*independent(e))
        check(margin>Q(1,10**6))
        print("Exponent",e,"margin, billionths",int(margin*10**9))
    coeff = (1-MU/8)*THETA-(Q(3,4)-MU/16)
    tail = lower([(coeff,Q(23)),(MU/4-HALF,Q(2))]
                 + neg_cross(MU/8,3*MU/8,Q(1,4)))
    check(coeff>0 and tail>Q(".006"))
    check(lower([(1,BASE),(-BETA,Q(2))])>0)
    print("Tail margin, billionths",int(tail*10**9))
    # Negative controls. Use bounds in the opposite direction.
    check(lower(scale(-1,binary(Q(0),Q(0),Q(".3"))))>0)
    w = lib["normalized_psd"](lib["powers"]["W"](2))
    r11 = lib["reciprocal"](w)[1,1]*(w[1][1]/sum(w[1])**2)**2
    bad = ((1-MU)*log_interval(r11)[0]/4
           +MU*log_interval(trial(2,0,[1,1,1]))[0]/32)
    check(bad > (1-MU/8)*THETA*log_interval(3)[1])
    print("Rejected perturbed mixture and uniform trial at exponent two")


if __name__=="__main__":
    main()
