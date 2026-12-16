"""Exact controls for ends.md. Uses only the Python standard library."""
from fractions import Fraction as Q
import json
from math import comb
from pathlib import Path


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def loss(t, s):
    q, a = 1-s, 2-s
    return q*(1 - (1 + s*s*t*a**(t-1))/(q+s*a**t))


def f(t, s):
    q, a = 1-s, 2-s
    return (t-1)*q + q*a**(1-t) + s*(a - q/a*(1+t*t*q) - 2*a**(t-1))


def ranks(t):
    # Center vacant or occupied. With a vacant center each arm is an edge.
    return [comb(t, j)*2**j + (comb(t, j-1) if j else 0) for j in range(t+2)]


def from_ranks(t, s):
    x = (1-s)/s
    w = [c*x**i for i, c in enumerate(ranks(t))]
    return (1-s)*(t+1) - sum(i*c for i, c in enumerate(w))/sum(w)


def bracket(t):
    lo, hi = Q(0), Q(t, 2**t)
    require(f(t, lo) > 0 > f(t, hi), "root bracket")
    for _ in range(60):
        mid = (lo + hi)/2
        if f(t, mid) > 0:
            lo = mid
        else:
            hi = mid
    return 1/hi - 1, 1/lo - 1


def main():
    require(all(f(t, Q(1, 20)) > 0 for t in (2, 3, 4)), "initial signs")
    require(Q(10*26+10*10*14, 2048) == Q(1660, 2048) < 1, "endpoint")
    require(Q(12*65+13*256, 65**2) == Q(4108, 4225) < 1, "nine")
    require(f(9, Q(1, 65)) < 0, "nine-arm switch")
    for t in range(5, 11):
        require(f(t, Q(t, 2**t)) < 0, "small sign")
    checks = 0
    for t in range(2, 33):
        # More distinct points than the degree after clearing denominators.
        for j in range(1, 2*t+6):
            s = Q(j, 2*t+6)
            q, a = 1-s, 2-s
            b = loss(t, s)
            require(b == from_ranks(t, s), "star polynomial")
            left = t*b - (t+1)*loss(t-1, s)
            right = s*q*a**(t-1)*f(t, s)/((q+s*a**t)*(q+s*a**(t-1)))
            require(left == right, "adjacent comparison")
            checks += 1
    page = json.loads(Path(__file__).with_name("phases.json").read_text(encoding="ascii"))
    for t in range(5, 10):
        g = page[str(2*t+2)]["20"]
        for u, shape in zip((t-1, t), g["shapes"][-2:]):
            require(shape["ranks"] == ranks(u), "last shapes")
            require(shape["parents"] == "0"*u + "123456789"[:u], "wrong star")
        lo, hi = map(Q, g["bounds"][-1])
        require(f(t, 1/(1+lo)) < 0 < f(t, 1/(1+hi)), "switch certificate")
        require(1/(1+lo) < Q(t, 2**t), "outside uniqueness range")
    require(page["10"]["20"]["shapes"][-2]["parents"] == "00123456", "path")
    print(f"PASS {checks} exact comparisons and five final switches")
    for t in (9, 11, 12, 16, 20, 32, 64):
        lo, hi = bracket(t)
        require(hi-lo < Q(1, 10**15)*lo, "insufficient precision")
        print(f"{t:2} arms, lambda approximately {float(lo):.12g}")


if __name__ == "__main__":
    main()
