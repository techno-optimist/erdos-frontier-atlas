"""Two exact threshold brackets, plus terminal-tree samples at activity 16."""
from fractions import Fraction as Q
import json


def require(ok):
    if not ok:
        raise ArithmeticError('bound failed')


def log_series(t):
    a = sum(t**j/j for j in range(1, 41))
    return a, a + t**41/(1-t)


def exponential(y):
    require(0 < y < 4)
    a = term = Q(1)
    for j in range(1, 31):
        term *= y/j
        a += term
    return a, a + term*(y/31)/(1-y/32)


def thresholds():
    l, r = Q('0.45461859'), Q('0.45461860')
    lo, hi = log_series(l), log_series(r)
    require((l*l+l)/(1-l) < 2*lo[0])
    require((r*r+r)/(1-r) > 2*hi[1])
    require(l/(1-l)*exponential(lo[0]/r**2)[0] > Q('15.6641'))
    require(r/(1-r)*exponential(hi[1]/l**2)[1] < Q('15.6642'))
    a, b = Q('2.23606797'), Q('2.23606798')
    require(a*a < 5 < b*b)
    u, v = (1+a)/4, (1+b)/4
    require(Q('15.6736') < u*(1+u)**5 < v*(1+v)**5 < Q('15.6737'))
    s = Q(19, 10)
    require(s**8 > 150 and s**6 > Q(75, 2) and s**2 > 2)
    require(1-Q(5, 32)-Q(11, 21) > Q('0.319'))
    require(Q(1, 1+a) < Q('0.310'))
    require(125*Q(3, 4)**40 < 1)


def terminal(h):
    lam, s = Q(16), Q(33, 17)
    low, high = Q(0), Q(1)
    for _ in range(200):
        mid = (low+high)/2
        if mid*(1+mid)**5 < lam:
            low = mid
        else:
            high = mid
    target = low
    digits = []
    for _ in range(40*h):
        k = 0
        while lam/(target*s**(k+1)) >= Q(21, 20):
            k += 1
        target = lam/(target*s**k)-1
        require(Q(1, 20) <= target <= Q(11, 10) and k <= 8)
        digits.append(k)
    require(digits[0] <= 5)
    odds, delta = s-1, Q(1, 17)
    for k in reversed(digits):
        delta = 1-k*Q(16, 33*17) - delta*odds/(1+odds)
        odds = lam/(s**k*(1+odds))
        require(0 <= delta <= 1)
    require(delta > Q('0.319'))
    require(low-100*Q(3, 4)**(40*h) <= odds <= high+100*Q(3, 4)**(40*h))
    return {'height': h, 'terminal_vertices': 2+len(digits)+2*sum(digits),
            'first_five': digits[:5]}


if __name__ == '__main__':
    thresholds()
    print(json.dumps({'normal_lower': '15.6641', 'failure_upper': '15.6737',
                      'samples_at_16': [terminal(h) for h in (1, 2, 3)]}))
