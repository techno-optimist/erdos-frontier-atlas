"""Uniform scale bounds for the explicit degree-nine construction."""
from pathlib import Path
from runpy import run_path
from fractions import Fraction as Q
from math import comb, factorial

data = run_path(str(Path(__file__).with_name("paths.py")))
need = data["require"]


def bounds(s):
    # All uses of s below majorize errors on (0,s].
    c = Q("1.21")
    rho = 1-s**10
    need(sum(abs(a)+abs(b) for a,b in data["H"][1:5]) < 10)
    need(s < Q(1,10))
    need(9-512*2*s*s > 20*(1+2*s*s)**8*s**3)
    need((1+s)**9-1+20*(1+s)**8*s**5 < 1)
    err = 10*c**8*s
    e = Q(1,10**6)
    for u,v in data["bounds"]:
        need(u*e+850*e**2+80*c**7*s < v*e)
    drift = Q("0.23e-9")
    need(178*e**2+err < drift)
    need(c**9+10*c**4+err < 100)
    need(Q("-0.49e-9")+drift < Q("-0.25e-9"))
    need(Q("10e-9")-drift > Q("9e-9"))
    need(Q("11e-9")+drift < Q("12e-9"))
    need(9/rho**19 < 10 and 10*s < Q("0.25e-9"))
    need(s**9*100**2 < Q("9e-9"))
    need(9*s/rho**10 + Q("12e-9") < Q("2e-8"))
    # Two ray comparisons and endpoint ball.
    need(Q("1.186") < c)
    need(5**9+10*5**4+10*5**8*s < 3*10**6)
    for floor, limit in [(Q("4e-9"),c), (Q("0.9"),5)]:
        need(floor-10*limit**8*s > s**9*(3*10**6)**2/2)
    C = 1+Q("0.186")/4
    need(C**9-1+10*C**4/4**5+10*s*C**8/4 < Q("0.6"))
    need(Q("0.006e-9")+Q(1700,6)*Q("1e-9")+err+drift < Q("0.3e-6"))
    need(Q("0.3e-6")+Q("2e-8") < Q("0.55e-6"))
    a = data["A"][-1][0]
    need(-a < Q("0.186"))
    need(rho*(-a*data["short"]/2-Q("0.002"))-4*s > Q("0.15"))


def coefficient_example(s):
    # P(w)=H(-iw). Coefficients of f_s in ascending order as Gaussian rationals.
    rho = 1-s**10
    a = [data["mul"](z,data["power"]((0,-1),k)) for k,z in enumerate(data["H"])]
    need(a[9] == (1,0))
    f = [(-rho**9,0)]+[(0,0)]*8+[(1,0)]
    for j in range(1,5):
        x,y = a[j]
        f[j] = data["scale"](s**(9-j)*rho**(9-j), (x,y))
        f[9-j] = data["scale"](s**(9-j)*rho**j, (-x,y))
    for j in range(10):
        x,y = f[j]
        need((x/rho**(9-j), y/rho**(9-j)) ==
             (-f[9-j][0]/rho**j, f[9-j][1]/rho**j))
    return f


if __name__ == "__main__":
    s = Q(1,10**12)
    bounds(s)
    f = coefficient_example(s)
    print("PASS  10 Gaussian rational coefficients, 0 < s <= 1/10^12")
    print("At the endpoint the certified excess is greater than", 3*s/20)
    try:
        bounds(1000*s)
    except ArithmeticError:
        print("PASS  rejected a scale outside these error bounds")
    else:
        raise ArithmeticError("control failed")
