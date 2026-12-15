"""Exact small examples for the change of basis and tail bound in mean.md."""
from fractions import Fraction as F
from math import floor, isqrt


def require(test):
    if not test:
        raise ArithmeticError("form or tail check failed")


def check(U, Q, M):
    """t in [1,2), rho=1/M. The input satisfies 1/M <= Q <= M."""
    W = U*Q/M
    D = U*W
    require(1 <= D and W <= U and D <= (U*Q)**2)
    records = []
    for j in range(M, 2*M):
        t = F(j,M)
        v = Q*t**3

        def dot(a,b):
            return U**2*(a[0]+a[1]*v)*(b[0]+b[1]*v) + W**2*a[1]*b[1]

        def sq(a):
            return dot(a,a)

        a,b = (1,0),(0,1)
        while True:
            if sq(b) < sq(a):
                a,b = b,a
            q = dot(a,b)/sq(a)
            if abs(q) <= F(1,2):
                break
            d = round(q)
            b = (b[0]-d*a[0], b[1]-d*a[1])
        require(abs(a[0]*b[1]-a[1]*b[0]) == 1)
        L2 = sq(a)
        require(L2 <= sq(b) and L2*sq(b) <= F(4,3)*D**2)
        # Independent shortest vector check. If a better vector than (1,0)
        # exists, 0 < k <= U/W suffices up to sign.
        bound = isqrt(int(U**2/W**2))
        trial = U**2
        for k in range(1,bound+1):
            i = floor(-k*v)
            trial = min(trial,sq((i,k)),sq((i+1,k)))
        require(L2 == trial)
        for i,k in (a,b):
            # Both endpoints suffice by monotonicity. The ordinate is
            # i*a+k*s with s/a=Q*t^3 and 0 < a <= 2U.
            for x in (t,t+F(1,M)):
                require((2*U*(i+k*Q*x**3))**2 <= 26**2*sq((i,k)))
        records.append((L2, sq(b)))
    # On [1,2) the proof gives the explicit constant 30.
    for n,(L2,_) in enumerate(sorted(records),1):
        require(n*D <= 30*M*L2)
    print("U Q M",U,Q,M,"minimum squared length",min(records)[0])
    return records


if __name__ == "__main__":
    for U,Q,M in ((16, F(1,8), 32), (32, F(2,3), 64),
                  (32, F(8), 64), (64, F(29,4), 128)):
        check(U,Q,M)
    U = 256
    L2, J2 = check(U,F(1),U)[0]
    require(L2 == 1 and J2 == U**2)
    require(J2 > 100*U)  # Reject an invalid uniform 10*sqrt(D) bound.
    print("Unbalanced example at t=1 passed, uniform shortcut rejected")
