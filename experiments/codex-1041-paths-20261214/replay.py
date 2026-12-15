"""Run the entire degree-family verification. Standard library only."""
from pathlib import Path
from runpy import run_path
from math import factorial
from fractions import Fraction as Q
from contextlib import redirect_stdout
from io import StringIO


def need(t):
    if not t:
        raise ArithmeticError('inconsistent test')


def controls():
    lib = run_path(str(Path(__file__).with_name('multipliers.py')))
    seeds = lib['seeds']
    need(sorted(seeds) == [5,8,9,11,13,15,17,19,21,23])
    for q, (_, points) in sorted(seeds.items()):
        # Change the first coefficient center by +10^-7 before isolation.
        start = points[0]
        points[0] += 10**7
        try:
            with redirect_stdout(StringIO()):
                lib['shape'](q, setup_only=True)
        except ArithmeticError:
            pass
        else:
            raise ArithmeticError('incorrect coefficient accepted for q=' + str(q))
        finally:
            points[0] = start
    print("PASS  ten altered coefficient centers rejected")
    for script in ('sevenfold', 'fourteen', 'sixteen'):
        other = run_path(str(Path(__file__).with_name(script+'.py')))
        data = other['CENTER']
        data[0] += 10**7
        try:
            with redirect_stdout(StringIO()):
                other['seed']()
        except ArithmeticError:
            pass
        else:
            raise ArithmeticError('incorrect coefficient accepted for '+script)
        finally:
            data[0] -= 10**7
    print('PASS  three altered double-point centers rejected')
    # Exact checks for the two analytic interpolation bounds.
    need(Q(5,4)**11 < 12)
    need(factorial(22)*12**22*Q(27183,10000)**5 < 10**47)
    need(sum(Q(1,factorial(i)) for i in range(10))+Q(2,factorial(10)) < Q(27183,10000))
    need(Q(401,1000)/(1-Q(80,150)) < Q(86,100))
    need(Q(201,1000)/(1-Q(144,200)) < Q(72,100))
    need(2*10**160*3**141*10**12 < factorial(141))
    need(2*factorial(22)*12**23*6**81*10**12 < factorial(82))
    need(Q(22,7) < 4*(1-Q(1,5)))
    print("PASS  interpolation margins and angle loss")


if __name__ == "__main__":
    controls()
    for f in ["seven", "scale", "twelve", "lift", "multipliers", "near", "neutral", "direct56",
              "visible", "evenpaths", "interval", "corridor", "corridor_alt",
              "sevenfold", "evenseven", "fourteen", "sixteen", "audit/physical",
              "twentyeight", "wide", "finite", "degrees"]:
        print("\nRunning", f + ".py", flush=True)
        run_path(str(Path(__file__).parent / (f + '.py')), run_name="__main__")
    print("PASS  all degree-family controls")
