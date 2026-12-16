"""Exact small-instance checks and planted failures for the two curvature tests."""
from pathlib import Path
from fractions import Fraction
from itertools import product
import json
import runpy

HERE = Path(__file__).resolve().parent
A = runpy.run_path(str(HERE/'curvature.py'))
B = runpy.run_path(str(HERE/'moments.py'))


def need(ok, why):
    if not ok:
        raise ArithmeticError(why)


def reject(f, message):
    try:
        f()
    except ArithmeticError as exc:
        need(str(exc)==message, 'unexpected reason for rejection')
    else:
        raise ArithmeticError('damage went undetected')


def exhaustive(d, lam):
    edges = list(range(7)) if d==2 else [0,1,2,1,4,4,6,7,6,9]
    scored = []
    for subset in product([0,1],repeat=len(edges)+1):
        if any(subset[i+1] and subset[j] for i,j in enumerate(edges)):
            continue
        scored.append((subset[0],sum(subset)))
    z = [sum(lam**k for j,k in scored if j == state) for state in (0,1)]
    m = [sum(k*lam**k for j,k in scored if j == state) for state in (0,1)]
    alpha=max(k for j,k in scored)
    gain=alpha-max(k for j,k in scored if not j)
    return z[1]/z[0], sum(m)/sum(z), m[1]/z[1]-m[0]/z[0], alpha, gain


def main():
    for lam in (Fraction(1,2),Fraction(1),Fraction(57),Fraction(80)):
        for d in (2,3):
            need(exhaustive(d,lam)==A['terminal'](lam,d),'terminal data')
    I = A['I']
    reject(lambda:I.val(0).reciprocal(), 'denominator')
    reject(lambda:B['Ball'](1,2).inv(), 'singular')
    # Drop all iterations after the Taylor seed. The tail modulus bound must fail.
    scope=A['curvature'].__globals__
    scope['DEPTH']=0
    reject(lambda:A['curvature'](2), 'tail seed')
    # A short moment series has far too large a remainder.
    scope=B['verify'].__globals__
    scope['K']=30
    reject(lambda:B['verify'](3),'series remainder')
    print(json.dumps({'terminal_comparisons':8,'planted_rejections':4}))


if __name__=='__main__':
    main()
