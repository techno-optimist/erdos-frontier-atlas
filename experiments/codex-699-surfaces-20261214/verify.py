"""Arithmetic controls for the two determinants. Standard library, Python >= 3.9."""
from fractions import Fraction as Q
from math import comb, gcd
from itertools import product
from random import Random


def check(value, reason):
    if not value:
        raise ArithmeticError(reason)


def expect_failure(label, func, *args):
    try:
        func(*args)
    except ArithmeticError as error:
        print("Rejected", label, "-", error)
        return
    raise ArithmeticError("failed to reject " + label)


def solve(triple):
    # Variables x,u,Delta. Each row means w dot point <= bound.
    mat = [list(map(Q, row)) for row in triple]
    for k in range(3):
        j = next((i for i in range(k, 3) if mat[i][k]), None)
        if j is None:
            return None
        mat[k], mat[j] = mat[j], mat[k]
        mat[k] = [a/mat[k][k] for a in mat[k]]
        for i in range(3):
            if i != k:
                mat[i] = [a-mat[i][k]*b for a,b in zip(mat[i], mat[k])]
    return tuple(row[-1] for row in mat)


def vertices(box):
    from itertools import combinations
    points = set()
    for triple in combinations(box, 3):
        p = solve(triple)
        if p and all(sum(i*j for i,j in zip(p, row)) <= row[3] for row in box):
            points.add(p)
    check(points, "empty exponent cell")
    return points


def cell(point):
    x, u, delta = point
    b = 2*x + u + delta
    S = 1 + 3*x + u - 3*b
    A = 1 + x - b
    error = -(u + A + 2*x)
    return x, u, b, S, A, error


def verify_scales(x0, dividing, r, mixed):
    # Closed limiting inequalities, suppressing bounded factors in the proof.
    box = [(-1,0,0,-x0), (0,-1,0,0), (0,0,-1,0), (3,2,3,1)]
    k = x0 + 2*dividing
    small = vertices(box + [(1,2,0,k)])
    big = vertices(box + [(-1,-2,0,-k), (3,1,3,1-r)])
    exponents = []
    for p in small:
        x,u,b,S,A,_ = cell(p)
        check(1-b-u/2 > 0 and A > 0 and b > 0, "zero surface weight")
        check(1-b <= 3*x, "third height too large")
        term = max(x,S)/6 if mixed else x/3
        exponents.append(u+A/8+term)
    check(max(exponents) < r < x0, "no gap for congruence count")
    det = []
    for p in big:
        x,u,b,S,A,e = cell(p)
        check(e+A < 0, "absolute error")
        check(max(S,u) < r, "failure of line spacing")
        check(e+S+7*u < 0, "sixth difference error")
        scale = sum(i*S+(5-i)*u+j*A for i,j in product(range(6),range(2)))
        for i in range(7):
            det.append(scale+i*e-r*(comb(i,2)+comb(12-i,2)))
    check(max(det) < 0, "integral determinant too large")
    power = x0/(1+x0)
    check(power > Q(1,6), "agreement lemma unavailable")
    print("Power", power, "cell vertices", len(small), len(big),
          "adic max", max(exponents), "determinant max", max(det))
    return power, max(exponents), max(det)


def row(n, j, bump=0):
    # Deliberately omit the label at n itself. These are not bad pairs.
    c = n-j
    v = gcd(j, c)
    v //= v & -v
    H = n//(2*v)
    M = n//2-1
    B = gcd(j-1, M)
    A = M//B
    d = (n-1)//gcd(n-1, j*c)
    a = d*j*c//((n-1)*A*v*v)
    s = (A*a*v*v-d)//(B*B)
    ell = (H-j//v)//B + bump
    check(d in (1,3) and A*B == H*v-1 and a*A*v*v == d+B*B*s, "labels")
    check(a*A**3 == d*ell**2+s*H**2, "square identity")
    check(d*B**2*ell**2 + a*A*(2*A*B+1) == d*H**2, "surface")
    check(gcd(s,a) == 1 and gcd(v,B) == 1, "primitive coordinates")
    return H, v, A, B, d, a, s, ell


def determinant(rows):
    # Bareiss elimination with pivoting.
    m = [row[:] for row in rows]
    prev, sign = 1, 1
    for i in range(len(m)-1):
        pivot = next((k for k in range(i,len(m)) if m[k][i]), None)
        if pivot is None:
            return 0
        if i != pivot:
            m[i], m[pivot] = m[pivot], m[i]
            sign = -sign
        pivot = m[i][i]
        for k in range(i+1,len(m)):
            for j in range(i+1,len(m)):
                m[k][j], rem = divmod(m[k][j]*pivot-m[k][i]*m[i][j],prev)
                check(rem == 0, "inexact elimination")
        prev = pivot
    return sign*m[-1][-1]


def local_determinants():
    mod, H = 2**192, 2**8
    m, h = 3, 8
    rng = Random(962699)
    # Every point is synthetic. Solve (1) of adic.md over Z/(2^192)
    # with a'=7 and d=3, then form determinants without truncating.
    pts = []
    for _ in range(24):
        l = 5 + (1 << m)*rng.randrange(2**20)
        z = H*(1+2*rng.randrange(2**16))
        B = 1
        for bit in range(1,192):
            val = 3*B**3*l**2+7*(z-1)*(2*z-1)-3*H**2*B
            if val & (1 << bit):
                B += 1 << bit
        A = (z-1)*pow(B,-1,mod) % mod
        check((3*B**2*l**2+7*A*(2*A*B+1)-3*H**2) % mod == 0, "lift")
        pts.append((A,B,l))
    out = []
    for d in (1,2,3):
        cols = [(i,j,k) for i,j,k in product(range(d+1), repeat=3)
                if i+j+k <= d and not (j >= 2 and k >= 2)]
        N = len(cols)
        bound = sum(sorted(m*i+h*j for i,j in product(range(N),repeat=2))[:N])
        for offset in (0, 4):
            det = determinant([[pow(A,i,mod)*pow(B,j,mod)*pow(l,k,mod) % mod
                                for i,j,k in cols] for A,B,l in pts[offset:offset+N]])
            check(det != 0, "dependent control")
            val = (det & -det).bit_length()-1
            check(val >= bound, "local valuation")
            out.append((N,bound,val))
    print("Local controls (columns, predicted minimum, observed valuation)", out)


def pole_control(cutoff=18):
    # Check purely numerical eliminations in weighted.md Section 2.
    # r is pole order over 0, p over infinity. Deg s=1 divisor
    # cases and the final trace argument still need mathematical proof.
    live = []
    for k in range(3,7):
        for r in range(0,10,2):
            for p in range(3):
                if p+r < 2 or max(9*p,3*k+3*r//2) >= cutoff:
                    continue
                if k == 3 and r+p == 2 and not p:
                    continue  # odd pole forces an extra zero
                sd = max(1, 3*p, 2*(r+p-2) if k == 3 else 1)
                if not p:
                    sd = max(sd, 2)  # remove rational inverse
                if 3*k+3*max(0,sd-3*p) >= cutoff:
                    continue
                live.append((k,r,p))
    check(live == [(3,2,1),(4,2,1)], "unexpected pole cases")
    check(not any(sum(signs) == -1 for signs in product((-1,1),repeat=4)),
          "four signs")
    print("Cases requiring the final trace argument", live)


if __name__ == "__main__":
    primary = Q(14,65), Q("0.0925"), Q("0.215"), True
    short = Q("0.224"), Q("0.059"), Q("0.2235"), False
    check(verify_scales(*primary) == (Q(14,79),Q(26821,124800),-Q(99,2600)),
          "published constants")
    check(verify_scales(*short)[0] == Q(28,153), "short route")
    print("Examples omitting the label at n",
          [row(n,j) for n,j in [(496,210),(6292,2331),(9892,3612)]])
    local_determinants()
    pole_control()
    expect_failure("incorrect square", row, 496, 210, 1)
    expect_failure("degree 19", pole_control, 19)
    expect_failure("oversized first range", verify_scales,
                   primary[0], Q("0.094"), *primary[2:])
    expect_failure("oversized second range", verify_scales,
                   primary[0], Q("0.09"), *primary[2:])
