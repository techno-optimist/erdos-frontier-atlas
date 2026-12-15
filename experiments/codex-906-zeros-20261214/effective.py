"""Rational checks for the two divisibility tables and effective.md."""
from fractions import Fraction as R
from math import factorial, gcd, isqrt


def need(ok):
    if not ok:
        raise ArithmeticError("row bound failed")


def cover(q0, q1, period, rows):
    need(0 < q0 < q1 and gcd(q0, q1) == 1)
    F, Q = [0, 1], [q0, q1]
    for _ in range(period):
        F.append(F[-1] + F[-2])
        Q.append(Q[-1] + Q[-2])
    missing = set(range(period))
    for d, r, j in rows:
        need(0 <= j < r and period % r == F[r] % d == Q[j] % d == 0)
        missing = {i for i in missing if i % r != j and (i+1) % r != j}
    need(not missing)


def offsets(d):
    Z = [0, 1] if d == 2 else [0, 1, -1] + [0, 1]*((d-3)//2)
    need(len(Z) == d and d <= 41)
    B, avg = [0], R(sum(Z), d)
    for j, z in enumerate(Z):
        need(1 <= abs(z - Z[j-1]) <= 2 and abs(z-avg) <= R(3,2))
        B.append(B[-1] + z - avg)
    need(B.pop() == 0 and max(B)-min(B) <= 2)
    v = sum(b*b for b in B)/d - (sum(B)/d)**2
    need(v <= R(1,4))
    if d % 2:
        need(v == (1 - R(1,d*d))/4)


S = 10**24


def exp_lower(x):
    need(abs(x) < 10)
    if x < 0:
        return 1/exp_upper(-x)
    # Positive series through degree 59. The tail is at most twice term 60.
    v = R(1)
    for k in range(59, 0, -1):
        v = 1 + R(x)*v/k
    return R((v*S)//1, S)


def exp_upper(x):
    if x < 0:
        return 1/exp_lower(-x)
    v = exp_lower(x) + R(1,S) + 2*R(x)**60/factorial(60)
    return R((v*S)//1 + 1, S)


def cosh_upper(x):
    return (exp_upper(x)+exp_upper(-x))/2


def cosh_lower(x):
    return (exp_lower(x)+exp_lower(-x))/2


def sinh_upper(x):
    return (exp_upper(x)-exp_lower(-x))/2


def sqrt_lower(x):
    return R(isqrt(int(R(x)*S*S)), S)


def sqrt_upper(x):
    return sqrt_lower(x) + R(1,S)


def atan(n, k):
    return sum(R((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(k))


def analytic(amplitude=R(".068"), radius=R(".108"), drift=R(".22")):
    # Machin's identity and the alternating series.
    p, P = R("3.14159265358979"), R("3.14159265358980")
    need(p < 16*atan(5,16)-4*atan(239,17))
    need(P > 16*atan(5,17)-4*atan(239,16))
    s, T = sqrt_lower(5), sqrt_upper(5)
    eps, a, xi, q = R(".003"), R(".49"), R(".003005"), exp_upper(-2*p)
    need(eps**2*(1+(a*T/20)**2) <= xi**2)
    # Residue bounds.
    t = 6*P*xi*exp_upper(3*P*xi)*q/(1-q)**2
    need(exp_upper(t)-1 < R(".04")*xi)
    u = exp_upper(2*P*xi)
    need(u*cosh_upper(3*P*xi/2)*(1+R(".04")*xi) < R("1.02"))
    need(u*R("1.5")*R(".04") < R(".062"))
    need(P*(sqrt_upper(40)*u*xi+41*R(".062")*xi**2/sqrt_lower(3))
         < amplitude*R(".98"))
    # Weighted theta comparison.
    hi = (exp_upper(P*T/8)+1)/2
    need(hi*exp_upper((exp_upper(-p)+exp_upper(-3*p))/(1-q)) < R("1.8"))
    z = R(".046")
    lo = (p - P**3*z*z/6)*(1-2*exp_upper(2*P*z)*q/(1-q))
    need(lo*exp_lower(-P*z*z) > 3)
    need(radius/sqrt_lower(4*p/T) < z)
    need(3*radius/sqrt_upper(2*P) > amplitude*R("1.8"))
    need(1+radius/sqrt_lower(p) < R(".9995")*cosh_lower(R(".35")))
    # Real time windows in (E)-(G), then unperturbed strip radius.
    for t,y,b,m,h in ((".4",".576",".91",".009",".06"),
                      (".025",".976",".115",".0061",".021"),
                      (".009",".991",".106",".0061",".0078")):
        t,y,b,m,h = map(R,(t,y,b,m,h))
        need(y*(cosh_upper(2*t)+sinh_upper(2*t)/s) < 1)
        x = exp_upper(-2*p*(y-R(".01")))
        need(16*P*y*x < b*(1-x)**3)
        need(2*xi*exp_upper(b*t) < m)
        d = (exp_lower(2*t)-exp_upper(-2*t))/2
        r2 = (1+R(4,5)*sinh_upper(2*t)**2)*(cosh_upper(2*t)-2*d/T)
        need(r2 < exp_lower(-2*h))
    need(b*m < drift*eps)
    need(R(".009")/R(".567") < R(".020"))
    need(R(".0061")/R(".9699") < R(".0068"))
    # The last time window has t=.009. All hyperbolic ratio bounds
    # below follow for smaller arguments by positive power series.
    need(t == R(".009"))
    need(cosh_upper(2*t)+sinh_upper(2*t)/s < 1+R(".914")*t)
    need(sinh_upper(2*t)/(2*t) < 1+R(".67")*t*t)
    need((R(".914")+R(".67")*t)*4/s/(1-R(".914")*t) < R("1.7"))
    e = eps*(2*a*T*R(".05")+drift*t)
    need(1/(1+R(".914")*t)-e > R(".991"))
    need(1/(1-R(".914")*t)+e < R("1.009"))
    need(2*R("1.009")*sinh_upper(2*t)/s+m < R(".023"))
    need(R(".023")/R(".991")**2-R(".977")/(1+R("1.009")**2) < R("-.45"))
    need(t*t/(2*(1+R(".991")**2)) < R(".00003"))
    need((1/s+t)**2 < R(".209"))
    # Final logarithmic inequalities.
    need(R(".5")-R(".06")**2/8 > a)
    need(a*T/2 < R(".55"))
    need(drift*R(".50003") < R(".1101"))
    need(2*a*T*R(".00003") < R(".0001"))
    for y,c,j,k in ((".05",".234",".117","0"),(".003",".278",".111",".448")):
        y,c,j,k = map(R,(y,c,j,k))
        need(R(".281")-R(".55")*y*R("1.7") >= c)
        need(R(".1101")+R(".55")*y*drift <= j)
        need(R(".45")-R(".55")*y >= k)
    need(R(".117")**2/(4*R(".234"))+R(".0001")-a < R("-.02"))
    x = R(".55")
    need(2*c*x > j and -c*x*x+j*x+R(".0001")**2/(4*a) < R("-.02"))
    need(1-4*x/s-(R("1.7")*x*x+drift*x)*eps > R(".014"))
    need(j*j/(4*c)+R(".0001")**2/(4*a)-k*R(".014")/eps < R("-.02"))
    goal = 1-R("1.7e-7")
    need(max(exp_upper(-R(".02")*eps**2), exp_upper(R("-.001")),
             1/cosh_lower(R(".025")), R(".9995")) < goal)


def main():
    long = [(2,3,1),(3,4,1),(7,8,7),(47,16,11),(23,24,11),(1103,48,2)]
    short = [(2,3,1),(3,4,0),(7,8,2),(23,24,15),(5,5,3),(11,10,2),
             (41,20,9),(31,30,6)]
    cover(31764193, 63408162, 48, long)
    cover(9, 68, 120, short)
    for d, _, _ in short:
        offsets(d)
    analytic()
    for fail in (lambda: cover(9, 68, 120, short[:-1]),
                 lambda: analytic(amplitude=R(".085")),
                 lambda: analytic(radius=R(".12")),
                 lambda: analytic(drift=R(".20"))):
        try:
            fail()
        except ArithmeticError:
            continue
        raise ArithmeticError("missed mutation")
    print("two periods, eight offset patterns, row bounds and four mutations passed")


if __name__ == "__main__":
    main()
