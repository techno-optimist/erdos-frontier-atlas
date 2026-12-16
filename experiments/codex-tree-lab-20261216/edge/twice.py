"""Integer grid checks for twice.md. Python 3.9+, no data files."""
from fractions import Fraction
from math import isqrt

N, S = 10**15, 10**25
LOW, MID, HIGH = -1540, -1310, 770
CUT, CENTER, TAIL = -106, 18, 1100
SHIFT, START, END = 10, 36, 165
Q = 4620981203732968  # q lies in [Q,Q+1] / 10^16
DEN = 10**16


def require(test, label):
    if not test:
        raise ValueError(label)


def ceil_ratio(a, b):
    return (a+b-1)//b


def fill():
    """lo[i]/S <= (241/240)^i <= hi[i]/S."""
    lo, hi = {0: S}, {0: S}
    for step, numerator, denominator in [(1, 241, 240), (-1, 240, 241)]:
        for j in range(1, 2701):
            i = j*step
            lo[i] = lo[i-step]*numerator//denominator
            hi[i] = ceil_ratio(hi[i-step]*numerator, denominator)
    return lo, hi


def exp_low(amount):
    """Return a lower bound on S exp(q * amount / S) for nonnegative amount."""
    require(amount >= 0, "negative argument")
    x = amount*Q//DEN
    term = total = S
    for k in range(1, 101):
        term = term*x//(S*k)
        if not term:
            break
        total += term
    return total


def exp_negative_high(amount):
    return ceil_ratio(N*S, exp_low(amount))


def verify():
    # Rational constants and grid limits used by the analytic argument.
    low = sum(Fraction(4, 3*(2*j+1)*3**(2*j+1)) for j in range(20))
    high = low + Fraction(4*9, 3*41*3**41*8)
    require(Fraction(Q, DEN) < low < high < Fraction(Q+1, DEN), "q interval")
    lo, hi = fill()
    require(lo[CUT]*Q*100 > 29*S*DEN and hi[CUT]*(Q+1)*1000 < 301*S*DEN, "qd")
    require(hi[LOW]*400 < S and hi[MID]*160 < S and lo[HIGH] > 20*S, "grid")
    require(2*(Q+1)*hi[CENTER] < S*DEN, "central concavity")
    require(24*lo[SHIFT] > 25*S and 1000*hi[SHIFT] < 1043*S, "cost ratio")
    require(hi[END] < 2*S, "perturbation interval")
    require(lo[TAIL] > 72*S, "tail cutoff")

    # Round up v and round down B on the grid. Every bound is in units of 1/N.
    def bump(i):
        return (S//10**6) * max(0, min(i, END)-START)**2

    v, B = {}, {}
    for i in range(-HIGH-TAIL-SHIFT, TAIL):
        if i <= CUT:
            arg = lo[i]
        elif i <= 0:
            arg = lo[CUT]
        else:
            arg = bump(i)+lo[CUT]+lo[i]+2*isqrt(S*lo[-i])-3*S
        v[i] = exp_negative_high(arg)
    for i in range(-2*HIGH, -2*MID+1):
        if i <= CUT:
            arg = 0
        elif i <= 0:
            arg = lo[i]-hi[CUT]
        else:
            arg = 3*S-bump(i)-hi[CUT]-2*(isqrt(S*hi[-i])+1)
        B[i] = N*exp_low(arg)//S

    node_error = ceil_ratio(N, 2*240**2)
    pair_error = ceil_ratio(9*N, 8*240**2)
    # U at a grid point. Outside the child range one v is below 10^-10.
    tail_bound = N+N//10**10
    u = {}
    for i in range(LOW, HIGH+1):
        best = tail_bound
        for j in range(-i-SHIFT-TAIL+1, (-i-SHIFT)//2+1):
            total = v[j]+v[-i-SHIFT-j]
            if total > best:
                best = total
        u[i] = ceil_ratio(exp_negative_high(2*lo[i])*(best+node_error), N)
    top = max(u.values())+node_error
    require(1000*top <= 999*N, "odd parent cap")

    # One child at or below d, at the upper endpoint of the central region.
    bound = max(tail_bound, max(v[j]+v[-CENTER-SHIFT-j]
                                for j in range(-CENTER-SHIFT-TAIL+1, CUT+1)))
    require(100*(bound+node_error) < 148*N, "central child sum")

    count, gap = 0, 2*N
    for j in range(MID, HIGH+1):
        for i in range(MID, j+1):
            if i+j > -START and j < CENTER:
                continue
            gap = min(gap, B[-i-j]-u[i]-u[j])
            count += 1
    require(gap >= pair_error, "even parent bound")
    print("PASS", len(u), "odd grid points,", count, "even child pairs")
    print("In units of 10^-15, upper odd mass", top,
          "and minimum pair gap", gap, "against", pair_error)


if __name__ == "__main__":
    verify()
