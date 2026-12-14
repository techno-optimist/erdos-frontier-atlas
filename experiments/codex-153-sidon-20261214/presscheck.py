"""Extra triangle constraint, exact rational certificate.
Run beside gaps.py with python3 -IB presscheck.py.
"""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
from importlib.util import module_from_spec, spec_from_file_location

spec = spec_from_file_location('gaps', Path(__file__).with_name('gaps.py'))
gaps = module_from_spec(spec)
spec.loader.exec_module(gaps)
eta, rho = F(1, 3), F(26, 64)
H = 1024
T = 10**12

def need(ok):
    if not ok:
        raise ArithmeticError('triangle certificate failed')

def bound_schur():
    def node(x):
        base, windows, prim = gaps.node(x)
        windows.append(eta*(gaps.primitive(x+rho)[0]-gaps.primitive(x-rho)[1]))
        return base, windows, prim
    rows = [node(F(i,H)) for i in range(H//2+1)]
    total = 0
    for (a,u,p),(b,v,q) in zip(rows,rows[1:]):
        low = min(a,b)-F(22,8*H**2)+sum(min(c,d) for c,d in zip(u,v))
        need(low>0)
        ratio = (q[1]-p[0])/low
        total += T*ratio.numerator//ratio.denominator+1
    return F(T,2*total)

def bound_envelope():
    N = 524288
    m = N*N
    total = 0
    for j in range(1,N+1):
        u = j*j
        v = u*(2*m-u)
        a,b = 478*m*m-158*v,20*v
        need(a>=16*b)
        # Active short candidate is d=3. Medium candidates are 4 and 5.
        best = min((a+8*b)*T//(6*b),
                   (3*a+49*b)*T//(24*b),
                   (3*a+76*b)*T//(30*b))
        # The unrestricted envelope for d>=6 attains its minimum
        # at one of the two integers around sqrt(Q), clipped from below.
        k = max(6,isqrt(a//b))
        for d in (k,k+1):
            best = min(best,(a+d*d*b)*T//(2*d*b))
        total += (2*j-1)*best
    return F(2*total,T*m)

if __name__=='__main__':
    gaps.operator_check()
    gaps.envelope_check()
    need(gaps.MULT==F(239,20) and gaps.LAMBDA_UP==F('4.442884'))
    need(eta==F(1,3) and rho==F(26,64))
    a = bound_schur()
    b = bound_envelope()
    c = 4*b - F(47,16) - rho*eta - gaps.MULT*gaps.LAMBDA_UP
    print('Augmented Schur lower bound', float(a))
    print('Augmented envelope lower bound', float(b))
    print('Density coefficient lower bound',float(c))
    print('Final asymptotic lower bound',float(a-eta/2+c))
    need(c>F('0.010') and a>F('30.219') and a-eta/2+c>F('30.062'))
