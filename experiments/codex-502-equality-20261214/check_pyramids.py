"""Rational checks of pyramids.md using both deletion types of Lisoněk's set.

Only Python's standard library is needed. The singular-parameter tests check
scalar calculations on formal inputs without assuming geometric realizations.
"""

from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product


def check(test):
    if not test:
        raise AssertionError("Failed identity")


def parameters(n, gamma, h, delta, x):
    gamma, h, delta = map(F, (gamma, h, delta))
    y = n * (n + 3) // 2 - x
    q = (gamma**2 - 1) / 4
    r = (gamma + h - delta) / 2
    s = r + delta
    a = (h - delta)**2 - 1 + 4 * r**2 / n
    b = (h + delta)**2 - 1 + 4 * s**2 / n
    c = h**2 - 1 + 4 * r * s / n
    alpha = q * (h+delta) / delta**2
    beta = q * (delta-h) / delta**2
    m = q * h / delta**2
    e = (a*b-c*c) / (4*q*c)
    k, o = e*x-b/c, e*y-a/c
    M = m*((a*x+b*y-4*q)/c-e*x*y)
    check(1-k*o == e*M/m)
    f, g = (s-r*b/c)/n, (r-s*a/c)/n
    lam, rho = f+e*alpha, g-e*beta
    d = (s*M/m-x*r+k*y*s)/n+alpha+k*beta
    dp = (r*M/m-y*s+o*x*r)/n-beta-o*alpha
    check(lam-k*rho == e*d and rho-o*lam == e*dp and dp+o*d == rho*M/m)
    eta = -q/n+4*q*r*s/(n*n*c)
    mu = eta+alpha*g-beta*f-e*alpha*beta
    check(q+s*(r*M/m-y*s+o*x*r)/n+f*y*s+n*eta == 0)
    check(q+r*(s*M/m-x*r+k*y*s)/n+g*x*r+n*eta == 0)
    w = h+(gamma+h)/n
    check(((h+delta)*(r*c-s*a)-(delta-h)*(s*c-r*b))/delta**2 == 2-delta**2+h*(gamma+h))
    check((a*b-c*c)/(4*delta**2) == F(n+2,2*n)*c-w*w+(n+2)**2*delta**2/(4*n*n))
    check(mu-q/2-e*m*m == q*((n+4)*(1-delta**2/4)+gamma*(h-gamma))/(n*c))
    return e, q, m, alpha, beta, k, o, M, lam, rho, d, dp, mu


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def matvec(A,x):
    return [dot(row,x) for row in A]


def deletion(removed):
    # The eight-dimensional zero-sum hyperplane of R^9.
    idx = range(9)
    I = [[int(i==j)-F(1,9) for j in idx] for i in idx]
    points = [[F(1,9)-int(i==j) for j in idx] for i in idx]
    points += [[int(i in pair)-F(2,9) for i in idx] for pair in combinations(idx,2)]
    center = points.pop(removed)
    points = [[v-w for v,w in zip(z,center)] for z in points]
    X, Y = ([z for z in points if dot(z,z)==radius] for radius in [2,4])
    check(len(X)+len(Y)==44)
    e,q,m,alpha,beta,k,o,M,lam,rho,d,dp,mu = parameters(8,3,3,2,len(X))
    u,v = ([sum(col) for col in zip(*S)] for S in (X,Y))
    check(dot(u,v)==M)
    A,B = ([[sum(z[i]*z[j] for z in S) for j in idx] for i in idx] for S in (X,Y))
    L = [[A[i][j]-alpha*I[i][j] for j in idx] for i in idx]
    R = [[B[i][j]+beta*I[i][j] for j in idx] for i in idx]
    check(matvec(R,u)==[-m*k*z for z in v])
    check(matvec(L,v)==[-m*o*z for z in u])
    FF = [[e*L[i][j]+lam*I[i][j] for j in idx] for i in idx]
    GG = [[e*R[i][j]+rho*I[i][j] for j in idx] for i in idx]
    P,Q = ([[[sum(z[i]*z[j]*z[t] for z in S) for t in idx] for j in idx] for i in idx] for S in (X,Y))
    for i,j in product(idx, repeat=2):
        check(dot(R[i],L[j]) == m*m*I[i][j]-m*e*v[i]*u[j])
        check(dot(Q[i][j],u) == m*(L[i][j]-k*R[i][j]+d*I[i][j]))
        check(dot(P[i][j],v) == m*(R[i][j]-o*L[i][j]+dp*I[i][j]))
        for t in idx:
            check(P[i][j][t] == dot(L[i],Q[j][t])/m+u[i]*GG[t][j])
            check(Q[i][j][t] == dot(P[i][t],R[j])/m+FF[i][t]*v[j])
    pairs = list(combinations_with_replacement(idx,2))
    for (i,j),(t,l) in product(pairs, repeat=2):
        value = sum(z[i]*z[j]*z[t]*z[l] for z in points)
        rhs = q*(I[i][t]*I[j][l]+I[i][l]*I[j][t])/2+dot(P[i][j],Q[t][l])/m
        rhs += FF[i][j]*R[t][l]+(rho*L[i][j]+mu*I[i][j])*I[t][l]
        check(value==rhs)
    print("Verified layers of sizes", len(X), len(Y), "through the fourth moment")


if __name__ == "__main__":
    cases = [(23,5,F(5,4),2), (16,9,-3,2), (9,7,F(3,2),1), (16,5,2,3)]
    for n,G,h,D in cases:
        for x in [1,n,n*(n+3)//2-1]:
            for delta in [D,-D]:
                check(parameters(n,G,h,delta,x)[0]==0)
    print("Verified singular scalar parameter checks")
    deletion(0)
    deletion(9)
