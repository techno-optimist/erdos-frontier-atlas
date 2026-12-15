"""Rational spot checks for the constants in patch.md, independent of effective.py.

The geometry, analytic arguments and passage to the limit are in the proof.
"""
from fractions import Fraction as F


def need(condition):
    if not condition:
        raise ArithmeticError("patch estimate failed")


def e(x, upper=True):
    """One-sided exponential bounds by Taylor with a geometric majorant."""
    x = F(x)
    need(abs(x) <= 25)
    if x < 0:
        return 1/e(-x, not upper)
    term = total = F(1)
    for j in range(1, 101):
        term *= x/j
        total += term
    return total + (2*term*x/101 if upper else 0)


def verify(loss=10**7, area=F("1e-50"), fit=F("2e-21"), core=F("1e-7")):
    p, P = F("3.14159"), F("3.14160")
    B, B1 = F("1.555"), F("1.556")
    need(B**2 < 4*p/(3*F("1.7321")) and B1**2 > 4*P/(3*F("1.732")))
    R, L = 10**40, 10**10
    nu = (1+F("1e-80"))**2
    need(B*4/3/e(F(1,16)) > F("1.9") and B1*4/3 < F("2.1"))
    # Jensen estimates at both scales and Markov on the annulus.
    need(e(".69") < 2 and e(3, False) > 14)
    need(48*P+36**2/F("1.38") < 1100)
    need(320*P+360**2//2 < 70000)
    need(P*(F("2.65")+F(".5")) < 10 and e("2.65", False) > 14)
    need((nu-1)*7*P*R*R/6 < 12 and 8*R < 2**139)
    need(12*64+20000+140*88000+180*70000 < 3*loss)
    need(2*loss/p/(2*10**7)+10*loss*(10*L)**2/(3*area*R**2) < 1)
    # Triangulation, matching and conversion from actual to ideal points.
    need(42**2*40**3*area < F("1.2e-21")**2)
    need(F("1.2e-21")**2*(5*L+1)**3 < F(".001")**2)
    need(F("1.2e-21")**2*F("1.001")**3 < fit**2)
    need(fit**2*(2*L+1)**3 < F("1e-5")**2)
    # Theta comparison on the two strips.
    h, H = F("2.09"), F("3.15")
    need(2*p/3 > h and P < H and e(-H*H/8, False) > F(".28"))
    need(1-e(-h/5) > F(".34"))
    need(e(-h*h/2)/(1-e(-3*h*h/2))+e(-h*h)/(1-e(-2*h*h)) < F(".14"))
    need(2*h/P*e(-h/10, False) > 1)
    ratio = 2*e(F(".63")-4*F("2.18"))
    need(ratio < 1 and H*(e(".63")+2)*e("-4.36")/(1-ratio) < F(".2"))
    # Product bounds and the affine remainder.
    need(400+8*(4*L+B1) < 40*L)
    need(2*F("1e-5")*40*L <= 8*10**6)
    need((nu-1)*(2*L+B1)**2 < 1)
    need(e(24, False) > 2*L and 2*F("1e-5")*(4+8*24) < F(".004"))
    need((50*F("3e-21")*16)**2*(2*L) < F("4e-13")**2)
    need(F(".37")**3*50 > 2)
    need(fit**2*40001**3 < F("1.7e-14")**2)
    need(2*F("1.7e-14")*(400+8*65000) < F("2e-8"))
    need(e((F("5.02")**2-25)/2) < F("1.12"))
    for r, goal in [(30, core), (25000, F(".01"))]:
        need(3*F("1.12")*(e(F("2e-8")+F("3e-12")*r*r)-1) < goal)
    # Gaussian cutoffs, shortest vector, amplitude and final hole.
    need((29-5)**2*3 > 25**2*2 and (24999-5)**2*3 > 30000**2*2)
    need(4*10**7+20+30000 < 30000**2//4 and e(-25) < F("1e-10"))
    need(3*B**2 > F(20,3) and 9*F(5,3) < 16)
    need(F("1.016")/nu > F("1.015") and B1*5/3 < F("2.6"))
    need((F(".015")*F("1.9"))**2 > F(".02")**2*5/3)
    need(2*core*e(5) < F(".00025"))


if __name__ == "__main__":
    verify()
    for bad in [dict(loss=10**6), dict(area=F("1e-52")),
                dict(fit=F("1e-20")), dict(core=F("1e-8"))]:
        try:
            verify(**bad)
        except ArithmeticError:
            continue
        raise ArithmeticError("missed negative control")
    print("patch constants and four negative controls passed")
