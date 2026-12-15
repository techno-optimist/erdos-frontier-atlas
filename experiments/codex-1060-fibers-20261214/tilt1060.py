"""Exact local and entropy inequalities for tilt1060.md. Standard Python 3.9+."""
from math import comb, factorial, log
from fractions import Fraction as F


def budget(odd, d):
    # return b times 100
    u = d - d % 2
    if odd:
        extra = {0: 0, 2: 200, 4: 18, 6: 0, 8: 200}.get(
            u, max(50*u-240, 70*u-492))
    else:
        extra = 55*max(0, u-4)
    return extra + 100*(d-u)


def test(yes, *data):
    if not yes:
        raise ArithmeticError(data)


def local(odd, L, t, rho, upper, low):
    u = 2*rho
    test(L**u.numerator * upper**u.denominator >= 1, odd, 'power')
    test(2*(L-1)/(L+1) > low, odd, 'log')
    cost = F(1)
    for d in range(0, 42, 2):
        if d and not (odd and d in (2, 8)):
            delta = (t+t**2-1) if d == 2 else t**d
            cost += delta*L**(-d//2)*(upper if d <= (6 if odd else 4) else 1)
        need = d-F(budget(odd, d), 100)
        test(cost**need.denominator <= L**need.numerator, odd, d)
    test((1+t*t/(L-t*t))**need.denominator < L**need.numerator, odd, 'tail')
    print('Odd' if odd else 'General', 'coefficient (display only)',
          log(L)-log(t)/2)


def entropy(c, low):
    return (c*c/6+c**4/(60*(1-c*c)))/low


def uniform_or_general(odd, rho, low):
    for r in range(1, 81):
        if odd and r < 22:
            continue
        for positive in (False, True):
            c = F(9, 50) if not positive and not odd and 4 <= r <= 8 else F(0)
            value = c*r/6 - entropy(c, low)
            if r % 2:
                value += F(1, 2)-c/(2*r+4)
            else:
                value += F(r, 2*r+2)
            for u in range(r+1):
                d = u - u % 2 + (2 if positive and not odd else 0)
                b = 0 if odd and d < 8 else budget(odd, d)
                value += F(b, 100)*(1+c*(r-2*u)/(r+2))/(r+1)
            test(value >= r*rho, 'rank', odd, r, positive, value)
    # Lower bound .55*(u-8) on the monotone term for r above 80.
    test(F(55, 100)*(F(1, 2)-F(8, 80)) > rho, 'tail of ranks')


def partitions(n, start=1):
    if not n:
        yield ()
    for x in range(start, n+1):
        for a in partitions(n-x, x):
            yield (x,)+a


def ranks(ws):
    # Ordered weights for the number of later sources k and their total u.
    counts = {(0, 0): 1}
    for w in ws:
        for (k, u), n in tuple(counts.items()):
            key = k+1, u+w
            counts[key] = counts.get(key, 0)+n
    h = len(ws)
    return [(k, u, n*factorial(k)*factorial(h-k))
            for (k, u), n in counts.items()]


def grouped(rho, low):
    c = F(2, 5)
    loss = entropy(c, low)
    count = configs = 0
    for J in range(1, 27):
        for ws in partitions(J):
            r = sum(i % 2 for i in ws)
            if r == 0 or r >= 22:
                continue
            h = len(ws)
            terms = ranks(ws)
            den = factorial(h+1)
            test(sum(z for _, _, z in terms) == den, 'mass')
            count += 1
            for v in range(8):
                # This lower bound does not require tilting.
                if 70*(J+2*v)-984 >= 36*r:
                    continue
                use = v < 4 and r >= 4
                scale = 5*(h+2)
                weight = sum(z*(scale+(2*(h-2*k) if use else 0))
                             *budget(True, v+u) for k, u, z in terms)
                value = F(weight, 100*den*scale) + (c*J/6-loss if use else 0)
                test(value >= rho*r, 'grouped', ws, v, value)
                configs += 1
    print(count, 'partitions and', configs, 'residual cases after the affine bound.')
    test(F(7, 10)*F(27, 2)-F(492, 100) >= 21*rho, 'large J')


if __name__ == '__main__':
    a, b = F(14, 125), F(9, 50)
    low, high = F(79, 1000), F(14, 100)
    local(False, F(1082327, 10**6), F(699525, 10**6), a, F(982435, 10**6), low)
    local(True, F(115203, 10**5), F(1), b, F(950327, 10**6), high)
    uniform_or_general(False, a, low)
    uniform_or_general(True, b, high)
    grouped(b, high)
    # A uniformly ranked receiver fails when four single sources fill it.
    test(sum(budget(False, i) for i in range(5)) < 5*100*4*a, 'uniform control')
    # Four units from one source are not four independent senders.
    test(sum(budget(False, i) for i in (0, 4)) == 0, 'repetition control')
    print('Rejected the uniform receiver and splitting grouped factors.')
