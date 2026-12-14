"""Floating-point diagnostics for the chirped factorial series in fock.md.

The reported counts use numerical winding and are not interval certificates.
Print the data for a figure with --json. The default run also probes extreme
order/degree ratios and the incorrect omission of the derivative rotation.
"""
import cmath
from functools import lru_cache
import json
import math
import sys

ALPHA = (math.sqrt(5)-1)/2


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


@lru_cache(maxsize=None)
def phase(m):
    return (-1 if m % 2 else 1) * cmath.exp(1j*math.pi*((ALPHA*(m*(m-1))) % 2))


def angle(n, j):
    return math.pi*(1-(ALPHA*(2*(n+j)+1)) % 2)


def weights(n, beta, j, radius):
    # Relative to the j-th summand, in angle coordinates centered on angle(n,j).
    # Count both tails down to < 1e-25 beyond the mode.
    up = down = 1.0
    a = [(0, 1)]
    for m in range(1, 100000):
        up *= radius*(n+j+m)**beta/(j+m)
        if m <= j:
            down *= (j-m+1)/((n+j-m+1)**beta*radius)
        else:
            down = 0
        a.append((m, up*phase(m)))
        if down:
            a.append((-m, down*phase(-m)))
        if m >= 12 and max(up, down) < 1e-25:
            return a
    raise ArithmeticError("tail")


def point(n, p, j):
    beta = 1-1/p
    x = j+0.5
    radius = x/(n+x)**beta
    Q = math.sqrt(x/(1-beta*x/(n+x)))
    terms = weights(n, beta, j, radius)
    u = 0j
    for _ in range(18):
        v, dv = 0j, 0j
        for m, a in terms:
            y = a*cmath.exp((m/Q)*u)
            v += y
            dv += (m/Q)*y
        if abs(v) < 1e-11:
            z = radius*cmath.exp(1j*angle(n, j)+u/Q)
            return z, x*abs(cmath.exp(u/Q)-1)
        u -= v/dv
    raise ArithmeticError(f"Newton at {(n,p,j)}")


def winding(n, p, radius, bins):
    beta = 1-1/p
    j = 0
    while (j+1)/(n+j+1)**beta <= radius:
        j += 1
    # Re-evaluate directly on the circle by Horner's rule after centering at j.
    a = dict(weights(n, beta, j, radius))
    mn, mx = min(a), max(a)
    values = [a[k] for k in range(mx, mn-1, -1)]
    samples = []
    for b in range(bins):
        z = cmath.exp(2j*math.pi*b/bins)
        v = 0j
        for y in values:
            v = v*z+y
        samples.append(v*z**mn)
    increments = [cmath.phase(u/t) for t, u in zip(samples, samples[1:]+samples[:1])]
    return j+round(sum(increments)/(2*math.pi)), max(map(abs, increments))


def plotdata(n, p=3, radius=5.0):
    beta = 1-1/p
    j, roots, error = 0, [], 0.0
    while j/(n+j+1)**beta <= radius or j < 6:
        j += 1
    for m in range(j+16):
        z, e = point(n, p, m)
        error = max(error, e)
        if abs(z) < radius:
            roots.append(z)
    sep = min(abs(z-w) for k,z in enumerate(roots) for w in roots[:k])
    require(sep > 0.01, "duplicate Newton candidates")
    w = winding(n, p, radius, 8192)
    if w[1] >= 1:
        w = winding(n, p, radius, 65536)
    require(w[0] == len(roots) and w[1] < 2.5, ("circle check", n, w, len(roots)))
    return {"p":p, "n":n, "radius":radius, "winding":w[0],
            "largest_angle_step":w[1], "min_separation":sep, "max_scaled_error":error,
            "zeros":[[z.real,z.imag] for z in roots]}


def check():
    for n in (0,125,1000):
        data = plotdata(n)
        data.pop("zeros")
        print(data)
    count = 0
    max_error = 0
    wrong = 0
    for p in (1.5, 2, 3, 7):
        for n in (0,1,19,10000,10000000):
            for j in (40,100,500,5000,50000):
                z, e = point(n, p, j)
                count += 1
                max_error = max(max_error,e)
                x = j+0.5
                r = x/(n+x)**(1-1/p)
                if n and x*abs(z/r-cmath.exp(1j*angle(0,j))) > 10:
                    wrong += 1
    require(max_error < 5, "scaled position error")
    require(wrong >= 50, "expected missing phase rotation to fail")
    print("Moving spiral", count, "cases, maximum scaled error", max_error)
    print("Scaled errors over 10 with derivative rotation omitted", wrong)


if __name__ == "__main__":
    if sys.argv[1:] == ["--json"]:
        print(json.dumps([plotdata(n) for n in (0,125,1000)]))
    else:
        check()
