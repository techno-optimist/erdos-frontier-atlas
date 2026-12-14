"""Generate the standalone distance viewer. Redirect stdout to an HTML file."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path
from fractions import Fraction as F
import json
import cmath

here = Path(__file__).resolve().parent


def trace(lib):
    """Display only. Numerically lift the short radial cut from the critical value."""
    poly=[complex(F(x*lib['D']**j,lib['M']),F(y*lib['D']**j,lib['M'])) for j,(x,y) in enumerate(lib['Q'])]
    def p(z,d=0):
        out=0j
        for k in range(16,d-1,-1):
            out=out*z+poly[k]*(1 if d==0 else k if d==1 else k*(k-1))
        return out
    c=complex(*lib['E16']['b'][-1])/1e11
    for _ in range(4):
        c-=p(c,1)/p(c,2)
    h,rho=lib['s']**16,lib['rho']
    a=p(c)
    # h is tiny. Use (rho^-16 - |1-ha|)/h in a stable form.
    u=float(h)
    b=1-u*a
    width=(float((rho**(-32)-1)/h)+2*a.real-u*abs(a)**2)/(abs(b)*(float(rho**(-16))+abs(b)))
    arms=[]
    for sign in (-1,1):
        arm=[c]
        for k in range(1,201):
            v=k/200
            z=(c+sign*v*cmath.sqrt(-2*b*width/p(c,2))) if k==1 else 2*arm[-1]-arm[-2]
            for _ in range(8):
                z-=(p(z)-a+v*v*b*width)/p(z,1)
            if abs(p(z)-a+v*v*b*width)>1e-14 or not (.182<z.real<.44 and -.065<z.imag<.13):
                raise ArithmeticError('cut rendering')
            arm.append(z)
        arms.append(arm)
    return [[round(z.real,10),round(z.imag,10)] for z in arms[0][:0:-1]+arms[1]]


def main():
    with redirect_stdout(StringIO()):
        run_path(str(here/'evenpaths.py'),run_name='__main__')
        replay = run_path(str(here/'corridor.py'))
        l,u,obstacles,path = replay['bracket']()
    if not F("2.0007657729450") <= l < u <= F("2.0007657734343"):
        raise ArithmeticError('unexpected distance bounds')
    cuts=[]
    for i,((x,y),side) in enumerate(obstacles[1:-1],1):
        px,py = path[i]
        if py!=y or side*(px-x)<=0:
            raise ArithmeticError('unexpected crossing')
        cuts.append([x,y,px])
    if len(cuts)!=582 or sum(p[2]<p[0] for p in cuts)!=87:
        raise ArithmeticError('unexpected crossing groups')
    data = dict(rows=cuts, endpoints=[path[0],path[-1]],
                cut=trace(replay),a=replay['E16']['a'],critical=replay['E16']['b'][-1])
    template=(here/'distance.html.in').read_text(encoding='utf-8')
    print(template.replace('__DATA__',json.dumps(data,separators=(',',':'))))


if __name__=='__main__':
    main()
