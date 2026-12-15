"""Check equations and witnesses for P502 / P503. This is not a proof assistant."""
from fractions import Fraction as F
from itertools import combinations, product
import json


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def scalar_algebra(n, gamma):
    """Rational evaluation of polynomial identities, with q, u and j substituted."""
    N = (n+1)*(n+2)//2
    q = (gamma**2-1)/F(4)
    u = 2*q/(n+2)
    H = n*u
    # Centroid argument. Test the coefficients of the two scalar variables.
    require((q+u)**2==(n+4)**2*u**2/4, 'inverse covariance mismatch')
    require(u+H/4==(n+4)*u/4 and q-H/2==u, 'mixed term')
    for s in (0,1):
        c = gamma-2*s
        require((n+2)*u*(gamma-s)-q*c==q*gamma,'centroid equation')
    def first(j):
        return n*(n+1)*j**2 - n*gamma*j + q-u/N
    def second(j):
        return (n+4)*((n+1)*j**2+(n+4)*u/(4*N)) - F(n+6,2)*gamma*j
    for j in (1,2,3):
        c = gamma-2*n*j
        require(first(j)==n*j*j+H/(2*N)+F(c*c-1,4)-q/N, 'constant block')
        residual = (q+u)**2/(N*j)+(n+4)*u*j - (2*u*(gamma-n*j)+q*c)
        require(second(j)==residual*j/u, 'scalar form of (6)')
        # Subtract to eliminate j squared.
        require((n+4)*first(j)-n*second(j)==
                -F(n, n+1)*(N*gamma*j-(n+4)*q), 'linear elimination')
    j = (n+4)*q/(N*gamma)
    require(4*N*N*gamma**2*first(j)==
            q*n*(n+1)*((n+8)*gamma**2-(n+4)**2), 'last identity')


def square_distances(gram):
    return {gram[i][i]+gram[j][j]-2*gram[i][j]
            for i,j in combinations(range(len(gram)),2)}


def gram(points):
    return [[sum(a*b for a,b in zip(x,y)) for x in points] for y in points]


def audit_projection(X,n,gamma):
    """Work with scaled squared distances gamma plus or minus one."""
    N = len(X)
    require(N==(n+2)*(n+1)//2,'cardinality')
    G = gram(X)
    require(square_distances(G)=={gamma-1,gamma+1},'squared distances')
    q = (gamma**2-1)/4
    u = 2*q/(n+2)
    s = sum(G[i][i] for i in range(N))/N
    h = [G[i][i]-s for i in range(N)]
    j = s/n
    c = gamma-2*s
    require(sum(t*t for t in h)==n*u and j*N*gamma==(n+4)*q, 'scalar moments')
    # The matrix of inner products of Z_i equals P(G o G)P.
    P = [[int(i==l)-F(1,N)-G[i][l]/(N*j) for l in range(N)] for i in range(N)]
    ZY = [[sum(a*b*b for a,b in zip(row,col)) for col in G] for row in P]
    for i,k in product(range(N),repeat=2):
        val = sum(a*b for a,b in zip(ZY[i],P[k])) + h[i]*h[k]/2
        require(val==q*P[i][k], 'projected quadratic identity')
    require(all(t*t==(2*c-4*j)*t+n*u/N for t in h),'two layers')
    return G


def examples():
    # Three equally spaced points, normalized by a common distance factor
    # squared of 2/3. Six copies of 1/3 give a rational vector of this length.
    line = [[F(i,3)]*6 for i in (-1,0,1)]
    audit_projection(line,1,F(5,3))
    ix = range(9)
    simplex = [[F(1,9)-int(i==k) for i in ix] for k in ix]
    outer = [[-a-b for a,b in zip(simplex[i],simplex[j])] for i,j in combinations(ix,2)]
    X = simplex+outer
    G = audit_projection(X,8,F(3))
    require({G[i][i] for i in range(9)}=={F(8,9)},'simplex radius')
    require({G[i][i] for i in range(9,45)}=={F(14,9)},'outer radius')
    require(all(G[i][:9].count(F(-7,9))==2 for i in range(9,45)),'pair labels')
    for i,j in product(ix,repeat=2):
        require(sum(x[i]*x[j] for x in X)==8*(int(i==j)-F(1,9)), 'covariance')
    # Damage controls. Moving one point preserves cardinality, but must
    # fail before any projected calculation can be trusted.
    for changed,reason in ((X[:-1],'cardinality'),(X[:],'squared distances')):
        if len(changed)==45:
            changed[0]=[x+1 for x in X[0]]
        try:
            audit_projection(changed,8,F(3))
        except ValueError as error:
            require(str(error)==reason,'unexpected control failure')
        else:
            raise ValueError('damaged example accepted')


def main():
    # After clearing denominators in each equality, separate degrees in n
    # and gamma are < 12. The scalar checks include all coefficients by
    # evaluation at 13 distinct arguments per variable. The auxiliary
    # equations are affine in s and at most quadratic in j.
    for n,g in product(range(1,14),range(2,15)):
        scalar_algebra(n,F(g))
    examples()
    print('169 scalar specializations, exact projection checks in dimensions 1 and 8')
    print('Rejected truncated and displaced witnesses')
    print(json.dumps(dict(problems=[502,503],arithmetic_checks=True,
                          formally_verified=False,general_maxima_determined=False),
                     separators=(',',':')))


if __name__=='__main__':
    main()
