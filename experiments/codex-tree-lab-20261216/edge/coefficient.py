"""Subcubic midpoint coefficient, bounds at delta = .353 and .354. Python 3.9+."""
from fractions import Fraction as Q
from math import ceil, floor

# i/H are the log labels. Use the quadratic on [-J/H, J/H].
H, K, J = 192, 1152, 4
D = Q(353, 1000)
E = (Q(7, 100), Q(2, 5))
A = Q(753, 1000)
N, P = 10**12, 10**36
MARGIN = N // 80000
B = Q(6931471805599, 10**13)
L = (B, B+Q(1, 10**13))


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def exp_bound(x, up):
    """(1+x/m)^m <= exp(x) <= (1-x/m)^(-m), m=2^64."""
    x = Q(x)
    m = 2**64
    require(-m < x < m, "exponential argument")
    if up:
        v = ceil(P/(1-x/m))
        for _ in range(64):
            v = (v*v+P-1)//P
    else:
        v = floor(P*(1+x/m))
        for _ in range(64):
            v = v*v//P
    return Q(v, P)


def product(a, b):
    t = [u*v for u in a for v in b]
    return min(t), max(t)


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def mult(x, a):
    return product((x, x), a)


def exponential(a):
    return exp_bound(a[0], False), exp_bound(a[1], True)


C = (mult(1+D, L), mult(1-D, L))
S = (mult(2*(Q(1, 3)+D), L), mult(2*(Q(1, 3)-D), L))
AMP = (mult(A, exponential(mult(-D, L))), (A, A))


def center(s, z):
    """Return intervals for w, phi and phi'' on a log interval z."""
    e, a = E[s], AMP[s]
    t = product(C[s], exponential(z))
    p = add((1, 1), add(mult(-1, product(S[s], z)), mult(-e/2, product(z, z))))
    dp = mult(-1, add(S[s], mult(e, z)))
    w = product(a, p)
    y = product(a, exponential(t))
    d2 = add((-e, -e), add(mult(2, product(t, dp)), product(add(t, product(t, t)), p)))
    return w, product(y, p), product(y, d2)


def analytic():
    b = sum(Q(2, (2*j+1)*3**(2*j+1)) for j in range(18))
    require(L[0] < b and b + Q(3, 3**37) < L[1], "log 2")
    require(Q(11, 25) < C[1][0] and C[0][1] < 1, "cost exponents")
    require(exp_bound(Q(3), False) > 20 and exp_bound(Q(6), True) < 405, "tail")
    require(exp_bound(Q(44, 5), False) * Q(11, 25) > 2*405, "small-label tail")
    require(exp_bound(Q(K-1, H), False)*Q(11, 25) > 100, "large-label tail")
    require(exp_bound(Q(100), False) > 10**40, "large child")
    require(exp_bound(Q(1), False) > Q(8, 3), "interpolation")
    require(8*H*H*MARGIN > Q(7, 2)*N, "grid slack")
    for s in (0, 1):
        for i in range(-J, J):
            w, phi, d2 = center(s, (Q(i, H), Q(i+1, H)))
            require(0 < w[0] <= w[1] <= 1 and 1 < phi[0] <= phi[1] <= 2, "center")
            require(d2[1] < 1 and 2*d2[0] > -AMP[1-s][0]*E[1-s], "curvature")


def peak(i, child):
    """Bound child sums for grid indices adding to -(i-K)."""
    t = 3*K-i
    # A child above K contributes at most 2/N. If one is below -K,
    # the other's array index must exceed t.
    ans = N+2
    if t < 2*K:
        ans = max(ans, N+max(child[t+1:]))
    for j in range(max(0, t-2*K), t//2+1):
        v = child[j]+child[t-j]
        if v > ans:
            ans = v
    return ans


def grid():
    # Each array uses index i+K at log label i/H.
    # phi and hi are lower and upper bounds; w always rounds up.
    phi, hi, w, factor = [[[0]*(2*K+1) for s in (0, 1)] for _ in range(4)]
    active = []
    for i in range(2*K+1):
        z = Q(i-K, H)
        if J < abs(i-K) < K:
            active.append(i)
        for s in (0, 1):
            if abs(i-K) <= J:
                a, b, _ = center(s, (z, z))
                phi[s][i], hi[s][i], w[s][i] = floor(N*b[0]), ceil(N*b[1]), ceil(N*a[1])
                continue
            t = product(C[s], exponential((z, z)))
            if i == 0:
                a, b = exponential(t)
                phi[s][i], hi[s][i], w[s][i] = floor(N*a), ceil(N*b), N
                continue
            f = ceil(N*exp_bound(-t[0], True))
            factor[s][i] = f
            v = 2*N if i == 2*K else N+2+MARGIN
            phi[s][i] = hi[s][i] = v
            w[s][i] = (v*f+N-1)//N
    for step in range(20):
        changed = False
        for s in (0, 1):
            for i in active:
                v = peak(i, w[1-s])+MARGIN
                if v > phi[s][i]:
                    phi[s][i] = hi[s][i] = v
                    w[s][i] = (v*factor[s][i]+N-1)//N
                    changed = True
        if not changed:
            break
    return phi, hi, w, step+1


def verify():
    analytic()
    phi, hi, w, passes = grid()
    for s in (0, 1):
        for i in range(2*K+1):
            require(N <= phi[s][i] <= hi[s][i] <= 2*N, ("phi", s, i-K))
            if i:
                require(0 < w[s][i] <= N-MARGIN, ("w", s, i-K))
            if i < 2*K-1 and (i < K-J or i >= K+J):
                require(H*(hi[s][i+1]-phi[s][i]) <= N, ("slope", s, i-K))
        require(hi[s][1] <= phi[s][0], "first decreasing step")
        require(w[s][2*K] <= 2, "last weight")
        for i in range(2*K+1):
            if abs(i-K) >= J:
                right = peak(i, w[1-s])
            else:
                # The all-central case has its own analytic proof.
                t = 3*K-i
                u = w[1-s]
                right = N+2
                if t < 2*K:
                    right = max(right, N+max(u[t+1:]))
                for j in range(max(0, t-2*K), t//2+1):
                    if max(abs(j-K), abs(t-j-K)) >= J:
                        right = max(right, u[j]+u[t-j])
            require(phi[s][i] >= right+MARGIN, ("fork", s, i-K, phi[s][i]-right))
    print("PASS", 2*(2*K+1), "grid values,", 4*J, "central cells,", passes, "passes")


def obstruction():
    """A chain of seven splits with tied continuations, now at delta=.354."""
    delta = Q(354, 1000)
    c = (mult(1+delta, L), mult(1-delta, L))
    path = [Q(k, 128) for k in (0, 5, -8, 45, -87, 245, -251, 400)]

    def cost(s, z):
        # Upper bound for c_s (exp(z) - 1), including negative z.
        return product(c[s], add((-1, -1), exponential((z, z))))[1]

    def tied(s, z):
        # Forty terms and the absolute geometric tail.
        total = Q(0)
        for k in range(40):
            total += cost(s ^ (k % 2), z)
            z = -z/2
        require(abs(z) < Q(1, 2) and c[0][1] < 1, "tail domain")
        return exp_bound(-total-4*abs(z), False)

    # Position zero has the cheaper sign, indexed by one.
    value = tied(0, path[-1])
    for i in range(6, -1, -1):
        s = 1-(i % 2)
        side = tied(1-s, -path[i]-path[i+1])
        value = (value+side)*exp_bound(-cost(s, path[i]), False)/2
    require(value > 1+Q(1, 10**6), "strict obstruction")
    print("PASS seven forks, normalized lower bound", floor(value*N), "/", N)


if __name__ == "__main__":
    verify()
    obstruction()
