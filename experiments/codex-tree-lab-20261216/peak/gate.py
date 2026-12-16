"""Exact rational local inequalities for the peak bound. Python 3.9+."""
from fractions import Fraction as Q
from itertools import product
import json


def need(ok,msg):
    if not ok:
        raise ArithmeticError(msg)


def check(penalty=208):
    c = Q(57,1000)
    phi1, phi3 = Q(329,1000), Q(59,1000)
    g = Q(penalty,1000)
    h, H = Q(26,1000), Q(67,1000)
    bounds = [
        (Q(0), Q(0), Q(0)),                   # no incoming edge or u=0
        (Q(1,2), phi1-g, Q(0)),               # j=0
        (Q(1,3), Q(0), g),                    # j=1, m=2
        (Q(1,3), h, g/2),                     # j=1, m=3
        (Q(1,3), H, Q(0)),                    # j=1, m>=4
        (Q(1,5), phi3, -H),                   # j=2, any m>=3
        (Q(1,9), Q(0), Q(0)),                 # j>=3
    ]
    need(0<g<phi1 and 0<2*h<=H,'transfer signs')
    a = ((phi1-1)/3,Q(0),(1+3*phi3)/9)
    need(a[2]>=Q(2,17),'large x replacement')
    limits=(4,9,24)
    count=0
    for u,F,G in bounds:
        need(1-c+u*(F-G)>0 and 1-c-u*G<1,'monotonicity')
        for j,x in enumerate(a):
            need(((j+1)*c-x)*limits[j]>=1-c-u*G,'large group')
        for i,j,k in product(*(range(L) for L in limits)):
            n=i+2*j+3*k
            z=Q(2,3)**i*Q(4,5)**j*Q(8,9)**k
            lhs=i*a[0]+j*a[1]+k*a[2]+(1-c)*(1-z)
            rhs=c*n*(1+(1-u)*z)+u*(F*z+G*(1-z))
            need(lhs<=rhs,'local inequality')
            count+=1
    return count


if __name__=='__main__':
    count=check()
    try:
        check(200)
    except ArithmeticError as exc:
        need(str(exc)=='local inequality','unexpected rejection')
    else:
        raise RuntimeError('weakened transfer passed')
    print(json.dumps({'surface':'S:triage:993','local_cases':count,
                      'damaged_transfer_rejected':True,'mean_lower':'943/2000'}))
