"""Integer enclosures for finite upper examples at rational activities."""
from fractions import Fraction as F
import json

U = 10**24


def check(ok, why):
    if not ok:
        raise ArithmeticError(why)


def ceil_ratio(x, y):
    return (x+y-1)//y


def enclose(activity, arities):
    # b is the vacancy probability and m is the unconditional mean.
    # z is the mean given vacancy. Intervals use U units per one.
    a, d = activity.numerator, activity.denominator
    b = (U, U)
    m = z = (0, 0)
    n = alpha = alpha0 = 0
    for k in (1,) + arities:
        # The first step joins one formal empty branch to make a leaf.
        n, alpha0, alpha = k*n+1, k*alpha, max(k*alpha, 1+k*alpha0)
        x = d*U**k
        b = (U*x//(x+a*b[1]**k), ceil_ratio(U*x, x+a*b[0]**k))
        z, w = (k*m[0], k*m[1]), (U+k*z[0], U+k*z[1])
        m = ((b[0]*z[0]+(U-b[1])*w[0])//U,
             ceil_ratio(b[1]*z[1]+(U-b[0])*w[1], U))
        check(0 <= b[0] <= b[1] <= U and m[0] <= m[1], 'invalid enclosure')
    return n, alpha, F(m[0], U*alpha), F(m[1], U*alpha)


def main():
    # lambda_5 = r*(1+r)^5 with r = (1+sqrt(5))/4.
    x, y = F('2.23606797749'), F('2.23606797751')
    check(x*x < 5 < y*y, 'square root')
    r, s = (1+x)/4, (1+y)/4
    low, high = r*(1+r)**5, s*(1+s)**5
    path = (1, 4, 3, 4, 5, 3, 10, 3, 12, 4)
    n, alpha, lo, _ = enclose(low, path)
    _, _, _, hi = enclose(high, path)
    check((n,alpha) == (2446757,1319089), 'order or maximum')
    check(F('0.8410946279') < lo <= hi < F('0.8410946280'), 'ratio')
    check(F('0.8410946280')-F('0.8410141') < F('0.000081'), 'width')
    print(json.dumps({'order': n, 'alpha': alpha, 'mean_ratio':
                      ['0.8410946279', '0.8410946280']}))


if __name__ == '__main__':
    main()
