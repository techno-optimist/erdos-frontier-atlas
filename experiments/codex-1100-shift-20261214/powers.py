"""Exact local entropy certificates for powers.md (standard library)."""
from fractions import Fraction as F
from functools import lru_cache


def W(e):
 if e==1:return [[464807383,149027669],[149027669,237137279]]
 if e==2:return [[2745,958,235],[958,2149,402],[235,402,1915]]
 if e==3:return [[1604,653,647,71],[653,1266,395,337],[647,395,1289,276],[71,337,276,1086]]
 if e==4:return [[1713,632,0,0,0],[632,1194,338,0,0],[0,338,1630,385,0],[0,0,385,1269,239],[0,0,0,239,1009]]
 if e==5:return [[1135,625,0,0,0,0],[625,1363,0,0,0,0],[0,0,1135,625,0,0],[0,0,625,1363,0,0],[0,0,0,0,1475,229],[0,0,0,0,229,573]]
 if e<=8:
  z={6:385,7:360,8:340}[e]
  return [[(1000 if i<e else z) if i==j else 0 for i in range(e+1)]for j in range(e+1)]
 raise ValueError("expected 1 <= e <= 8")


@lru_cache(None)
def log_interval(x):
    x = F(x)
    if x <= 0:
        raise ValueError("nonpositive argument to log")
    def atanh_series(r):
        y = (r-1)/(r+1)
        if not (0 <= y <= F(1,3)):
            raise ValueError("log argument out of range")
        z = y
        total = F(0)
        for j in range(14):
            total += 2*z/(2*j+1)
            z *= y*y
        return total, total + 2*z/(29*(1-y*y))
    count = 0
    while x < 1:
        x *= 2
        count -= 1
    while x >= 2:
        x /= 2
        count += 1
    low, high = atanh_series(x)
    a,b = atanh_series(F(2))
    if count < 0:
        a,b = b,a
    return low+count*a, high+count*b


def normalized_psd(matrix):
    """Check strict positive definiteness by successive Schur complements."""
    n = len(matrix)
    a = [[F(v) for v in row] for row in matrix]
    if any(len(row)!=n for row in a) or any(
        a[i][j] < 0 or a[i][j]!=a[j][i] for i in range(n) for j in range(n)
    ):
        raise ValueError("expected entrywise nonnegative symmetric matrix")
    total = sum(map(sum,a))
    for r in range(n):
        if a[r][r] <= 0:
            raise ValueError("matrix is not positive definite")
        for i in range(r+1,n):
            for j in range(r+1,n):
                a[i][j] -= a[i][r]*a[r][j]/a[r][r]
    return [[F(v)/total for v in row] for row in matrix]


def certificate(e,theta):
    w = normalized_psd(W(e))
    pi = list(map(sum,w))
    r = [F(0)]*(e+1)
    v = [F(0)]*(e+1)
    cd,uv = {},{}
    active = [(c,u) for c in range(e+1) for u in range(e+1) if w[c][u]>0]
    for c,u in active:
        d,j = min(c,u),abs(c-u)
        r[d] += w[c][u]/2
        r[d+e-c] += w[c][u]/2
        v[j] += w[c][u]
        cd[c,d] = cd.get((c,d),0)+w[c][u]
        uv[u,j] = uv.get((u,j),0)+w[c][u]
    def local(c,u):
        d,j = min(c,u),abs(c-u)
        p = w[c][u]/cd[c,d]
        q = w[c][u]/uv[u,j]
        k = w[c][u]/(pi[c]*pi[u])
        return k*k/(r[d]*r[d+e-c]*v[j]*p*q)
    def projection_squared(c):
        if e > 1:
            return 4*e
        s = F(306917526,10**9)
        return 1/((1-s)*(s if c==0 else 1-s))
    tilt = F(31564,10**6)
    results = []
    for c,u in active:
        if c>u:
            continue
        cost = (1-tilt)*log_interval(local(c,u)*local(u,c))[1]/8
        cost += tilt*log_interval(projection_squared(c)*projection_squared(u))[1]/4
        results.append(theta*log_interval(e+1)[0]-cost)
    return min(results)


def main():
    theta = F(8895833,10**7)
    if theta*log_interval(2)[1] >= log_interval(F(1852641,10**6))[0]:
        raise ArithmeticError("failed the squarefree base comparison")
    for e in range(1,9):
        margin = certificate(e,theta)
        if margin <= F(1,10**9):
            raise ArithmeticError(f"local check failed for exponent {e}")
        print(f"e={e} margin in billionths >= {int(margin*10**9)}")
    if not (6**50 < 10**39 and F(89,100)-F(31564,10**6)*F(11,100) < theta):
        raise ArithmeticError("large exponents")
    if certificate(1,F(8895831,10**7)) > 0:
        raise ArithmeticError("smaller exponent accepted")
    try:
        normalized_psd([[1,2],[2,1]])
    except ValueError:
        pass
    else:
        raise ArithmeticError("indefinite matrix accepted")
    print("Large exponents checked and both negative controls rejected")


if __name__ == "__main__":
    main()
