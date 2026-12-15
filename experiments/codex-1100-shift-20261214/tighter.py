"""Rational verification of the two entropy majorants in tighter.md."""
from fractions import Fraction as Q
from functools import lru_cache


@lru_cache(None)
def log_interval(x):
    if x <= 0:
        raise ValueError("nonpositive argument")
    x = Q(x)
    y = (x-1)/(x+1)
    z = y
    total = Q(0)
    for m in range(64):
        total += 2*z/(2*m+1)
        z *= y*y
    error = 2*abs(z)/(129*(1-y*y))
    return total-error, total+error


def lower(terms):
    s = Q(0)
    for a,x in terms:
        lo, hi = log_interval(x)
        s += a*(lo if a >= 0 else hi)
    return s


def neg_cross(a,b,x):
    return [(a,x),(b,1-x)]


def neg_entropy(x):
    return neg_cross(x,1-x,x)


def derivative(c,x):
    return [(c,1-x),(-c,x)]


def margins(base,t,d):
    if not (0<t<1 and 0<d<=2*t*(1-t)):
        raise ValueError("inadmissible correlation")
    u = (1-t+d)/2
    v = d/(2-2*t)
    out = []
    for c in (Q(0),t):
        for q in (Q(0),Q(1)):
            # 4 log M - 4 L + 2 J - F*
            expr = [(4,base)] + neg_cross(4*c,4-4*c,t)
            expr += [(q-2*c,t-d/2),(-2+2*c+q,1-t-d/2),(-2*q,d/2)]
            expr += neg_cross(q,1-q,d)
            expr += neg_cross(1-c+q,1+c-q,u)
            expr += neg_cross(q/2,1-c-q/2,v)
            out.append(lower(expr))
    a, r, z = (1-t)/2, (1-t*t)/2, (1-t+2*t*t)/2
    # 4 log M - G(t)
    out.append(lower([(4,base)] + neg_cross(2*r,2-2*r,r)
                     + neg_entropy(z) + neg_cross((1-t)*a,(1-t)*(1-a),a)))
    # -G'(t)
    out.append(lower(derivative(2*t,r)+derivative(Q(1,2)-2*t,z)
                     +neg_cross(-a,a-1,a)+derivative(a,a)))
    # global quadratic domination
    out.append(1+t/2-Q(25,48)
               +lower(derivative(1,r)+derivative(-1,z)+derivative(Q(-1,2),a)))
    return out


def main():
    t, d = Q(".357285067"), Q(".262920754")
    values = margins(Q("1.850326"),t,d)
    scale = 10**9
    if min(values) <= Q(1,scale):
        raise ArithmeticError("insufficient margin")
    print("Certified margins in billionths:", [int(y*scale) for y in values])
    if min(margins(Q("1.850325"),t,d)) >= 0:
        raise ArithmeticError("lower base incorrectly accepted")
    if min(margins(Q("1.850326"),t,Q(".263"))) >= 0:
        raise ArithmeticError("perturbed correlation incorrectly accepted")
    print("Rejected lower base and perturbed correlation")


if __name__ == "__main__":
    main()
