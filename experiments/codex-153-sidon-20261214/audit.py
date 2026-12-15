"""Alternate integer quadrature, exact small Sidon tests and negative controls."""
from fractions import Fraction as F
from math import comb, isqrt


def check(ok):
    if not ok:
        raise ArithmeticError('independent check failed')


def pi_bound():
    # Integrate x^8(1-x)^8(25+816x^2)/(1+x^2) by polynomial division.
    p = [0]*19
    for j in range(9):
        p[j+8] += 25*comb(8, j)*(-1)**j
        p[j+10] += 816*comb(8, j)*(-1)**j
    ans = 0
    for j in range(18, 1, -1):
        ans += F(p[j], j-1)
        p[j-2] -= p[j]
    check(p[:2] == [-12656, 0] and ans == 9940)
    return -4*ans/p[0]


def operator_bound(triangle=False):
    H, S, T = (1536 if triangle else 512), (16384 if triangle else 8192), 10**10
    # Lower sums for A and upper sums for B, different from gaps.py.
    a = H*S**4
    cells = []
    for j in range(S):
        z = j+1
        first = 4*z*z*S*T//(S**3+S*S*z+S*z*z+z**3)+1
        cells.append((z**4, first, H*(S**4-j**4)))
    side = []
    for i in range(H+1):
        m = i*S**4
        total = 0
        for z4, first, dec in cells:
            a0 = 4*a*T//(a+i*z4)
            b0 = first*dec//(dec+m)+1
            total += a0-b0
        side.append(F(total, T*S))
    cap = F(4442884, 10**6)
    check(cap**2 > 2*pi_bound()**2)
    base = [F(239, 20)*(u+v-cap)+F(79, 6) for u, v in zip(side, reversed(side))]

    # Integer bisection for 4/3*x^(3/4).
    def root(i):
        low, high = 0, 2*T
        target = (4*T)**4*i**3
        while low+1 < high:
            mid = (low+high)//2
            if (3*mid)**4*H**3 <= target:
                low = mid
            else:
                high = mid
        check((3*low)**4*H**3 <= target < (3*high)**4*H**3)
        return low
    values = [root(i) for i in range(H+1)]

    def mass(lo, hi, sign):
        lo, hi = max(0, lo), min(H, hi)
        return F(values[hi]-values[lo]+values[H-lo]-values[H-hi]+sign*2, T)-F(hi-lo, H)

    total = 0
    for i in range(H//2):
        floor = min(base[i], base[i+1])-F(11, 4*H**2)
        for width, weight in [(6, 4), (26, F(14,3) if triangle else 4), (52, 4), (11, 3), (44, 3)]:
            w = width*H//64
            left = mass(i-w, i+w, -1)
            right = mass(i+1-w, i+1+w, -1)
            floor += min(left, right)*weight/2
        check(floor > 0)
        ratio = 2*mass(i, i+1, 1)/floor
        total += -((-ratio.numerator*T)//ratio.denominator)
    ans = F(T, total)
    check(ans > F('30.01'))
    return ans


def envelope_bound():
    N, T = 524288, 10**10
    m = N*N
    total = 0
    for j in range(1, N+1):
        u = j*j
        # Q(j^2/N^2) = a/b.
        v = u*(2*m-u)
        a = 478*m*m-158*v
        b = 20*v
        k = isqrt(a//b)
        check(k >= 4)
        lo = (a+k*k*b)*T//(2*k*b)
        hi = (a+(k+1)**2*b)*T//(2*(k+1)*b)
        total += (2*j-1)*min(lo, hi)
    ans = F(2*total, T*m)
    check(ans > F('14.008'))
    return ans


def triangle_integral():
    # Nonuniform right mesh j^3/N^3 and exact comparison of candidate integers.
    # Multiply by 3 to make all gap penalties integers.
    N, T = 196608, 10**11
    den = N**3
    total = 0
    last = 0
    for j in range(1, N+1):
        x = j**3
        q = 20*x*(2*den-x)
        p = 478*den**2-158*(q//20)
        k = max(6, (1+isqrt(1+4*p//q))//2)
        check((k==6 or k*(k-1)*q<=p) and k*(k+1)*q>=p)
        check(p>=16*q)
        candidate = (k*k*q+p)*T//(2*k*q)
        for d in range(1,6):
            cost=3*d*d-3*max(4-d,0)**2+int(d>=4)
            candidate=min(candidate,(q*cost+3*p)*T//(6*q*d))
        total += (x-last)*candidate
        last = x
    return F(2*total,T*den)


def triangle_bound():
    a,b = operator_bound(True),triangle_integral()
    c = 4*b-F(47,16)-F(26,192)-F(239,20)*F("4.442884")
    check(a>F("30.219") and c>F(".010"))
    check(a+c-F(1,6)>F("30.062"))
    print("Three-shift lower bounds", float(a),float(c),float(a+c-F(1,6)))


def small_sets():
    count = 0
    for mask in range(1, 1 << 11):
        A = [0]+[j+1 for j in range(11) if mask >> j & 1]
        D, n = A[-1], len(A)
        sums = sorted({x+y for x in A for y in A})
        diff = {x-y for x in A for y in A if x != y}
        sidon = len(sums) == n*(n+1)//2
        check(sidon == (len(diff) == n*(n-1)))
        if not sidon:
            continue
        count += 1
        gaps = [y-x for x, y in zip(sums, sums[1:])]
        pressure = 0
        for d, w in [(1, 5), (2, 3), (3, 1)]:
            a = sum(x+d in sums for x in sums)
            b = sum(x+d in diff for x in diff)
            check(4*a >= b)
            pressure += w*a
        check(sum(max(0, 4-d)**2 for d in gaps) >= pressure)
        cor = [sum(x+k in sums for x in sums) for k in range(6)]
        for k in range(1,2*D+2):
            check(0<=4*sum(x+k in sums for x in sums)-sum(x+k in diff for x in diff)<=6*n)
        check(2*(cor[4]+cor[5]-cor[1])<=len(sums)+5*n)
        res = sum(3*max(0,4-d)**2-int(d in (4,5)) for d in gaps)
        check(2*res >= 6*pressure + 2*cor[1]-len(sums)-5*n)
        for h in (2, 3, 4):
            direct = sum((h-k)*sum(x+k in diff for x in diff) for k in range(1, h))
            window = sum(comb(sum(x+j in diff for j in range(h)), 2)
                         for x in range(-D-h+1, D+1))
            check(direct == window)
    check(count == 145)
    print('Small Sidon sets', count)


def controls():
    from importlib.util import module_from_spec, spec_from_file_location
    from pathlib import Path
    spec = spec_from_file_location('gaps', Path(__file__).with_name('gaps.py'))
    gaps = module_from_spec(spec)
    spec.loader.exec_module(gaps)
    for name, value, test, why in [
            ('TARGET', F(31), gaps.operator_check, 'Schur inequality'),
            ('MULT', F(11), gaps.envelope_check, 'tail')]:
        previous = getattr(gaps, name)
        try:
            setattr(gaps, name, value)
            test()
        except ArithmeticError as error:
            check(str(error) == why)
        else:
            raise ArithmeticError('planted failure escaped')
        finally:
            setattr(gaps, name, previous)


if __name__ == '__main__':
    print('Independent Schur lower bound', float(operator_bound()))
    print('Independent integral lower bound', float(envelope_bound()))
    triangle_bound()
    small_sets()
    controls()
    print('Both planted failures rejected')
