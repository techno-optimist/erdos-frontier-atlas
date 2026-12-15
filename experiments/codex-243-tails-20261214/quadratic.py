"""Quadratic rate in problem 243. Check the field identities and finite remainder."""
from fractions import Fraction as Q
import json
from math import isqrt

# (A,b) -> (prime, root, steps in the backward recurrence)
TESTS = {
    (3, 1): (7, 1, 2),
    (16, -1): (11, 4, 5),
    (64, -1): (13, 3, 3),
    (252, -1): (19, 6, 3),
    (1932, -1): (11, 5, 1),
    (2700, -1): (11, 4, 5),
}


def need(condition, reason):
    if not condition:
        raise ValueError(reason)


def params(d, variant):
    if variant == 0:
        return d*d, d*d+16*d+2, 4*d**3+48*d*d-63
    return d*d-4, d*d-8*d-2, 4*d**3-48*d*d-24*d+257


def field_check(d, variant):
    """Arithmetic in Q[r]/(r^2+r-1/A). Pairs give coefficients of 1,r."""
    A,T,N = params(d,variant)
    def product(x,y):
        a,b = x
        c,e = y
        return a*c+Q(b*e,A), a*e+b*c-b*e
    z = (2*d,0) if not variant else (Q(2*A,d),Q(4*A,d))
    need(product(z,z)==(4*A,0),'wrong radical')
    a,b = product((2,-4),z)
    a,b = a+1,b-A  # U = A r^2 + 2(1-2r)z
    need(2*a-b==T and product((a,b),(a-b,-b))==(N,0),'wrong trace or norm')
    lam = 6 if not variant else -6
    target = 144*d+63 if not variant else 168*d-257
    need(4*d*(d+lam)**2-N==target,'wrong residual')


def square(n):
    return n>=0 and isqrt(n)**2==n


def candidates():
    result = {(3,1)}
    stronger = []
    for variant in (0,1):
        for d in range(-16,10000):
            A,T,N = params(d,variant)
            if A<=0 or not square(N):
                continue
            result.add((A,-1))
            if any(square(T+s*2*isqrt(N)) for s in (-1,1)):
                stronger.append(A)
    return result,sorted(stronger)


def eliminate(A,b,p,t,depth):
    need(p>=2 and all(p%q for q in range(2,isqrt(p)+1)),'not prime')
    def P(j):
        return (A*j*(j+1)+b)%p
    need(P(t)==0,'not a root')
    allowed = {-P(t+1)%p}
    for i in range(t-1,t-depth-1,-1):
        target = {P(i)*v%p for v in allowed}
        allowed = {x for x in range(p) if x*(x+P(i+1))%p in target}
    need(not allowed,'predecessor survives')


def main():
    # Also test the field identities on more points than their cleared degrees.
    for variant in (0,1):
        for d in range(3,23):
            field_check(d,variant)
    all_cases,extra = candidates()
    need(all_cases==set(TESTS),'unexpected finite list')
    need(extra==[16,64,252,2700],'unexpected trace list')
    for (A,b),trial in TESTS.items():
        eliminate(A,b,*trial)
    for bad,msg in [((16,-1,11,4,4),'predecessor survives'),
                    ((252,-1,19,7,3),'not a root')]:
        try:
            eliminate(*bad)
        except ValueError as error:
            need(str(error)==msg,'wrong negative control')
        else:
            raise ValueError('damaged input accepted')
    print('Trace and norm identities checked. Shortened and shifted obstructions rejected.')
    print(json.dumps({'k':2,'candidates':len(all_cases),'finite_survivors':0,
                      'erdos243_solved':False},separators=(',',':')))


if __name__=='__main__':
    main()
