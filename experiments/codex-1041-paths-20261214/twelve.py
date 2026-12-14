"""Exact replay of the degree-twelve lemniscate construction. Python 3.9+."""
from fractions import Fraction as F

# For 1 ≤ j ≤ 6 the arrays below encode (X_j + i(H_j + Y_j)) * 10^(-16).
H = [0, -174503131020249, -6140845404606387, -9266607697263496,
     8710092013813764, 16236076071994360, 0]
X = [0, -1079541, -2130438, 4125142, 6836564, -2376464, -2686035]
Y = [0, -1667735, -916430, 972928, 0, 0, 2686035]
Q = [(F(x, 10**16), F(h + y, 10**16)) for h, x, y in zip(H, X, Y)]
Q += [(0, 0)] * 5 + [(0, 1)]

# Gaussian rationals. On taking a unit step in a chosen direction d,
# expand Q(a+td) in t by Horner's rule.
def add(u, v):
    return u[0] + v[0], u[1] + v[1]

def mul(u, v):
    return u[0]*v[0] - u[1]*v[1], u[0]*v[1] + u[1]*v[0]

def upper(u):
    return abs(u[0]) + abs(u[1])

def lower(u):
    return max(abs(u[0]), abs(u[1]))

def expansion(a, d=(1, 0)):
    poly = [Q[-1]]
    for b in reversed(Q[:-1]):
        poly = [add(x, y) for x, y in zip([b] + [mul(t, d) for t in poly],
                                          [mul(t, a) for t in poly] + [(0, 0)])]
    return poly

def check(test):
    if not test:
        raise ArithmeticError("inequality failed")

centers = [
    (25620985540, 97330139522),
    (25620985543, -97330139533),
    (86001131712, 44806101272),
    (86001131719, -44806101274),
    (-50833297082, 80127418333),
    (-50833297088, -80127418342),
    (58597377006, 6),
    (-68419115729, -369),
    (-67999080999, 365),
    (-42286152751, 13),
    (-1470667860, 0),
]
A = [(F(x, 10**11), F(y, 10**11)) for x, y in centers]
delta, r = F(1, 10**9), F(1, 10**4)
check(len(A) == 11 and len(Q) == 13 and Q[6][0] == -Q[6][1])
for i, a in enumerate(A):
    for b in A[:i]:
        check(max(abs(a[0]-b[0]), abs(a[1]-b[1])) > F(1, 1000))
    e = expansion(a)
    check(upper(e[1]) + sum(k*upper(e[k])*delta**(k-1) for k in range(3, 13))
          < 2*lower(e[2])*delta)
    check(sum(upper(e[k])*delta**k for k in range(1, 13)) < F(1, 10**15))
    t = e[0][0]*10**14
    check(t < -5 if i < 10 else 150 < t < 160)
print("PASS  11 critical discs")

check(lower(e[2]) > F(1, 2))
check(upper(e[1]) < F(1, 10**9))
check(sum(upper(e[k])*(2*r)**k for k in range(3, 13)) < F(1, 10**10))
print("PASS  slit comparison")

for d in [(F(3, 5), F(4, 5)), (F(-7, 50), -1)]:
    u = [v[0] for v in expansion(A[-1], d)]
    check(u[0] > F(1, 10**12) and u[1] > -F(1, 10**9))
    check(u[2] > F(1, 10) and u[3] > 0 and u[4] > 0)
    check(u[5] > 1 and u[12] > F(9, 10))
    check(sum(abs(t) for t in u[6:12]) < F(1, 4))
print("PASS  2 positive rays")
