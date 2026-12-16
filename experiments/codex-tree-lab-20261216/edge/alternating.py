"""Bracket the second transition in alternating.md. Python 3.9+, standard library."""
from fractions import Fraction as Q
from math import ceil, floor, isqrt

# All stored grid values have unit 1/N. A and B are indexed by 0 and 1.
N, P = 10**14, 10**36
H, K, D = Q(167, 40000), 1440, 16
MARGIN = (N+119999)//120000
A0, A1, B0, B1 = -20, 16, -40, 50
BASE = Q(1499, 2000)
q0 = sum(Q(4, 3*(2*i+1)*3**(2*i+1)) for i in range(20))
q1 = q0 + Q(12, 41*3**41*8)


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def exp_bound(x, up=False):
    """Use (1+x/m)^m <= exp(x) <= (1-x/m)^(-m), with outward rounding."""
    m = 2**64
    x = Q(x)
    require(-m < x < m, "exponential domain")
    if up:
        t = ceil(P/(1-x/m))
        for _ in range(64):
            t = (t*t+P-1)//P
    else:
        t = floor(P*(1+x/m))
        for _ in range(64):
            t = t*t//P
    return Q(t, P)


def analytic():
    require(Q(46, 100) < q0 < q1 < Q(463, 1000), "q")
    require(exp_bound(D*H) > Q(1069, 1000) and D*H < Q(7, 100), "price")
    require(6 <= K*H and H < Q(1, 200), "grid span")
    require(2*q1*exp_bound(A1*H, True) < 1, "concavity")
    require(exp_bound(B1*H, True) < Q(5, 4), "even central cap")
    require(exp_bound(Q(29, 10)) > 18 and exp_bound(Q(58, 10), True) < 350,
            "negative tail")
    require(Q(42, 100)*exp_bound(Q(828, 100)) > 700, "negative tail slope")
    require(q0*exp_bound((K-1)*H) > 100 and exp_bound(100) > 10**40,
            "positive tail")
    require(Q(MARGIN, N) > Q(7, 16)*H**2, "rounding margin")


def central(sign, i):
    return B0 <= i <= B1 if sign else A0 <= i <= A1


def values():
    """Enclose each prescribed value of phi. Use the smallest outer trial values."""
    arrays = [[[0]*(2*K+1) for _ in range(2)] for _ in range(4)]
    low, high, weight, factor = arrays
    for j in range(2*K+1):
        i = j-K
        left = q0*exp_bound(i*H)
        right = q1*exp_bound(i*H, True)
        for s in (0, 1):
            lo, hi = (left, right) if s else (2*left, 2*right)
            factor[s][j] = ceil(N*exp_bound(-lo, True))
            if i == -K:
                a, b = exp_bound(lo), exp_bound(hi, True)
            elif i == K:
                a = b = Q(2)
            elif not central(s, i):
                a = b = Q(N+1+MARGIN, N)
            elif s == 0:
                a = b = 2*BASE
            elif i <= 0:
                a, b = BASE*exp_bound(lo), BASE*exp_bound(hi, True)
            else:
                a = 4*BASE*exp_bound(-2*q1*exp_bound(-i*H/2, True))
                b = 4*BASE*exp_bound(-2*q0*exp_bound(-i*H/2), True)
            low[s][j], high[s][j] = floor(N*a), ceil(N*b)
            weight[s][j] = N if i == -K else (high[s][j]*factor[s][j]+N-1)//N
    return arrays


def suffix(row):
    w = row[:]
    for j in range(2*K-1, -1, -1):
        if w[j] < w[j+1]:
            w[j] = w[j+1]
    return w


def peak(s, j, child, suff):
    """Upper bound on required child sums, in shifted indices."""
    target = 3*K-j-(0 if s else D)
    ans = N+1  # A child above the grid has mass at most 1/N.
    if target < 2*K:
        ans = max(ans, N+suff[target+1])  # A child below the grid.
    i = j-K
    if not s and i > A0:
        # The first child is at or below B0.
        for u in range(max(0, target-2*K), K+B0+1):
            ans = max(ans, child[u]+suff[max(0, target-u)])
    elif s and B0 < i < B1:
        # The second child is at or above A1.
        for u in range(max(0, target-2*K), 2*K+1):
            ans = max(ans, child[u]+suff[max(K+A1, target-u)])
    else:
        # Every pair with sum >= target dominates a pair with sum exactly target.
        for u in range(max(0, target-2*K), target//2+1):
            val = suff[u]+suff[target-u]
            if val > ans:
                ans = val
    return ans


def solve():
    low, high, weight, factor = values()
    for step in range(20):
        changed = False
        for s in (0, 1):
            child = weight[1-s]
            suff = suffix(child)
            for j in range(1, 2*K):
                if central(s, j-K):
                    continue
                value = peak(s, j, child, suff)+MARGIN
                if j < 2*K-1:
                    value = max(value, high[s][j+1]-floor(N*H))
                if not s and j-K > A1:
                    value = max(value, int(2*BASE*N))
                if value > low[s][j]:
                    low[s][j] = high[s][j] = value
                    weight[s][j] = (value*factor[s][j]+N-1)//N
                    changed = True
        if not changed:
            break
    return low, high, weight, step+1


def certify():
    analytic()
    low, high, weight, steps = solve()
    for s in (0, 1):
        child = weight[1-s]
        suff = suffix(child)
        for j in range(2*K+1):
            i = j-K
            a, b, w = low[s][j], high[s][j], weight[s][j]
            require(N <= a <= b <= 2*N, ("phi", s, i))
            if i != -K:
                require(0 < w <= N-MARGIN, ("weight", s, i))
            if not s and i <= A1:
                require(b <= 2*BASE*N, ("A small", i))
            if not s and i >= A0:
                require(a >= 2*BASE*N, ("A large", i))
            if s and i >= B1:
                require(w <= BASE*N-MARGIN, ("B large", i))
            if j < 2*K-1 and not (central(s, i) and central(s, i+1)):
                require(high[s][j+1]-a <= N*H, ("slope", s, i))
            need = peak(s, j, child, suff)
            require(a >= need+MARGIN, ("fork", s, i, a-need))
        require(high[s][1] <= low[s][0], "first slope")
    print("PASS", 2*(2*K+1), "grid points,", steps, "passes")


def obstruction():
    s = Q(2139, 2000)
    y, x, w, a, t, v = [Q(k, 1000) for k in (932, 763, 1347, 291, 1105, 282)]

    def up_root(u):
        return Q(isqrt(floor(P*P*u))+1, P)

    def even(u):
        require(u >= 1, "label in tied continuation")
        if u == 1:
            return Q(1)
        return 2*exp_bound(-q1*u)*odd(up_root(1/u))

    def odd(u):
        child = Q(1) if s*u >= 1 else up_root(1/(s*u))
        return 2*exp_bound(-2*q1*u)*even(child)

    z = 1/(x*y)
    u = 1/(s*z*w)
    other = 1/(a*u)
    end = 1/(s*other*t)
    require(min(w, t, 1/(s*y)) > 1, "even lower bound domain")
    z1 = exp_bound(-q1*end)*odd(v)
    z2 = exp_bound(-2*q1*other)*(even(t)+z1)
    z3 = exp_bound(-q1*u)*(odd(a)+z2)
    z4 = exp_bound(-2*q1*z)*(even(w)+z3)
    z5 = exp_bound(-q1*y)*(odd(x)+z4)
    total = z5+even(1/(s*y))
    require(total > 2+Q(7, 10**6), "strict obstruction")
    print("PASS obstruction, lower bound", floor(total*N), "/", N)


if __name__ == "__main__":
    certify()
    obstruction()
