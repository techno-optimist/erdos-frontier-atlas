"""Outward interval checks for the degree-seven multiplier."""
from fractions import Fraction as F
from itertools import permutations
from math import factorial
from pathlib import Path
from runpy import run_path

library = run_path(str(Path(__file__).with_name("multipliers.py")))
S, I, C, box, upper, log, norm, check, factor = (
    library[name] for name in ("S", "I", "C", "box", "upper", "log",
                                "norm", "check", "factor")
)

# f1, f2, f3, r1, r2, x, d  in units of 10^(-14).
CENTER = [-68242037246509, 208897844212661, -198896972268276,
          -110192028242967, 25767300277910, -15676556742739, 57888920725267]


def equations(X):
    """Seven residuals and their Jacobian."""
    g, b, c, r, s, x, d = X
    residual = []
    J = []
    for j, z in enumerate((C(r), C(s), C(x, 1), C(d))):
        p = [C(1)]
        for _ in range(7):
            p.append(p[-1]*z)
        u = 7*p[6] + 3*p[2]*c + 2*p[1]*b + g
        v = 42*p[5] + 6*p[1]*c + 2*b
        def record(y, row, slope, imag=False):
            row += [C(0)]*4
            row[3+j] = slope
            residual.append(y.y if imag else y.x)
            J.append([w.y if imag else w.x for w in row])
        record(u,[C(1),2*z,3*p[2]],v)
        if j == 2:
            record(u,[C(1),2*z,3*p[2]],v,True)
            y = p[7] + p[3]*c + p[2]*b + p[1]*g
            record(y,p[1:4],u,True)
        if j == 3:
            record(v,[C(0),C(2),6*z],210*p[4]+6*c)
    return residual, J


def seed():
    X = [box(F(x,10**14)) for x in CENTER]
    R = box(F(1,10**11)).b
    residual = equations(X)[0]
    J = equations([x+I(-R,R) for x in X])[1]
    delta = factor(J)[1]([-u for u in residual])
    check(max(upper(x) for x in delta)*10**12 < S)
    g,b,c,r,s,x,d = [a+y for a,y in zip(X,delta)]
    check(g.b < 0 and r.b < 0 < s.a and s.b < d.a)
    check((210*d*d*d*d+6*c).a > 0)
    print('PASS degree-seven seed',g,b,c,r,s,x,d)
    Z = [C(r), C(s), C(x,1), C(x,1), C(d)]
    # Mean rows at the five distinct points, then the imaginary slope at d.
    rows = []
    for j,z in enumerate(Z):
        u,v = z*z,z*z*z
        if j == 3:
            rows.append([box(0),box(0),-u.y,box(0),-v.y,box(0)])
        else:
            rows.append([z.x,u.x,box(0),v.x,box(0),box(-1)])
    rows.append([box(0),box(0),2*d*d,box(0),3*d*d*d,box(0)])
    factor(rows)
    print('PASS mean matrix')
    return Z


def mode(Z):
    """Rows V, R, J for columns U1,U2,U3,W1,W2,W3 and input x."""
    rows = []
    logs = []
    for i,z in enumerate(Z+[Z[-1],Z[-1]]):
        imag = i == 3
        slope = i >= 5
        logs.append(-log(norm(z)))
        w = [z,z*z,z*z*z]
        row = []
        for a in range(6):
            j = a%3+1
            u = w[j-1].y if imag else w[j-1].x
            if a >= 3 and (imag or i == 6):
                u = -u
            if slope:
                row.append((u*j,u if a < 3 else -u))
            else:
                row.append((u,box(0)))
        row.append((box(0),box(1)) if slope else (box(int(not imag)),box(0)))
        rows.append(row)
    check(all(upper(u)<=8*S for row in rows for entry in row for u in entry))
    check(sum(upper(u) for u in logs)<7*S)
    return rows,logs


def expansion(data,indices,cols,zeros):
    """Expand determinant in powers of p through degree 50, then divide by p^zeros."""
    rows,logs = data
    terms = {}
    for perm in permutations(cols):
        mask = tuple(i for i,a in zip(indices,perm) if 3<=a<=5)
        sign = (-1)**sum(a>b for j,a in enumerate(perm) for b in perm[j+1:])
        coeff = [box(sign)]
        for i,a in zip(indices,perm):
            u,v = rows[i][a]
            if i < 5:
                coeff = [coeff[0]*u]
            else:
                coeff = [u*x+v*y for x,y in zip(coeff+[box(0)],[box(0)]+coeff)]
        old = terms.get(mask,[box(0)]*len(coeff))
        terms[mask] = [x+y for x,y in zip(old,coeff)]
    t = [box(0)]*51
    for mask,coeff in terms.items():
        L = sum(logs[i] for i in mask)
        e = box(1)
        for j in range(51):
            for k,c in enumerate(coeff):
                if j+k<=50:
                    t[j+k] += c*e
            e = e*L/(j+1)
    check(all(u.a<=0<=u.b for u in t[:zeros]))
    # At |p|<=1/2 all tails after division, even by p^3, are below 1e-12.
    check(8*factorial(7)*4*8**7*2*7**49*10**12 < 2**49*factorial(49))
    return t[zeros:]


def evaluate(coeff,p):
    r = box(0)
    for a in reversed(coeff):
        r = r*p+a
    e = box(F(1,10**12)).b
    return r+I(-e,e)


PI = I(31415926535*S//10**10,(31415926536*S+10**10-1)//10**10)


def cosine_sinc(t):
    check(upper(t)<=4*S)
    check(2*4**42*10**23 < factorial(42))
    def series(shift):
        r = box(0)
        u = -t*t
        for j in reversed(range(21)):
            r = u*r+box(F(1,factorial(2*j+shift)))
        e = box(F(1,10**23)).b
        return r+I(-e,e)
    return series(0),series(1)


def small_kernel(m,symbol):
    def sine(j):
        k = j%m
        sign = 1
        if 2*k>m:
            k = m-k
            sign = -1
        t = 2*k*PI/m
        return sign*t*cosine_sinc(t)[1]
    H = [box(F(k,m))*symbol(box(F(k,m))) for k in range(1,m//2+1)]
    K = [2*sum(sine(j*k)/u for k,u in enumerate(H,1))/m for j in range(m)]
    a,b = K[1],K[2]
    check((2*a-b).a>9*S)
    for j in range(3,m):
        check((b-K[j]+K[j-2]).a>5*S)
        check((a-b+K[j-1]-K[j-2]).b<4*S)
    print('PASS inverse kernel for m =',m)


def replay():
    data = mode(seed())
    A = expansion(data,range(6),range(6),2)
    B = expansion(data,[0,1,2,3,4,6],range(6),1)
    C0 = expansion(data,range(7),range(7),1)
    M = expansion(data,range(5),[0,1,2,4,5],1)

    def symbol(t):
        return evaluate(A,t)/evaluate(B,t)
    N = 512
    worst = 0
    for j in range(N):
        t = I(j*S//(2*N),(j+1)*S//(2*N))
        h = symbol(t)
        check(100*h.a>48*S and 100*h.b<54*S)
        for u in (C0,M):
            y = evaluate(u,t)
            check(y.a*y.b>0)
        cos,sinc = cosine_sinc(2*PI*t)
        err = 4*PI*sinc/h - (box(F(59,4))+F(23,2)*cos-2*(2*cos*cos-1))
        worst = max(worst,upper(err))
    print('Maximum interval bound for trigonometric error',worst/S)
    check(worst<2*S)
    small_kernel(7,symbol)
    small_kernel(9,symbol)
    print('PASS all sevenfold determinant and symbol tests')


if __name__ == '__main__':
    replay()
