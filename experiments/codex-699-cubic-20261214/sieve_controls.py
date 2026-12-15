"""Positive and planted-failure controls for the finite i=3 checks."""
from math import gcd, isqrt
from pathlib import Path
import runpy

root = Path(__file__).parent
one = runpy.run_path(str(root/"sweep.py"))
two = runpy.run_path(str(root/"recheck.py"))
check = two["check"]


def rejects(call):
    try:
        call()
    except (ArithmeticError, ValueError):
        return
    raise AssertionError("planted failure not rejected")


def controls():
    for n in range(2, 10000):
        expected = all(n % i for i in range(2,isqrt(n)+1))
        check(one["prime"](n) == two["prime"](n) == expected, ("small prime",n))
    for test in (one["prime"],two["prime"]):
        check(not test(3825123056546413051),"pseudoprime to the first 11 bases")
        rejects(lambda: test(318665857834031151167461))

    total = 0
    for n in range(8,5001,4):
        u = n // (n & -n)
        v = u // gcd(u,3)
        D = (n-1)//gcd(n-1,3)
        fac = one["factors"](D)
        js = [j for j in range(4,n//2+1) if 3*j*(n-j)%(n-1) == 0]
        check(sorted(one["columns"](n,D,fac)) == js, ("all CRT roots",n))
        want = [(j,j*(j-1)*(j-2)%(n//2-1)==0) for j in js if j%v == 0]
        check(sorted(two["inspect"](n,fac)) == want, ("v restriction",n))
        total += len(js)
    print("Direct enumeration through 5000 agrees on", total, "CRT columns")

    # Plasma AI's cubic follow-up. Dropping the condition at t=0 introduces
    # these false positives even with the labels at t=1 and t=2 in place.
    for n,j in ((76672,26775),(175492,60606)):
        D = (n-1)//gcd(n-1,3)
        fac = one["factors"](D)
        check(j in one["columns"](n,D,fac), "lost planted column")
        check((j,True) in two["inspect"](n,fac,False), "lost planted v-free match")
        check((j,True) not in two["inspect"](n,fac), "v condition omitted")
        rejects(lambda: list(two["inspect"](n,fac[1:])))
    rejects(lambda: list(two["inspect"](36,[35])))
    print("PASS prime-range, pseudoprime, missing or composite factor and row-label controls")


if __name__ == "__main__":
    controls()
